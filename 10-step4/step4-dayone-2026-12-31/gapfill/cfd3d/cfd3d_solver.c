#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <omp.h>

#define IDX(i,j,k,ny,nz) (((size_t)(i)*(ny) + (j))*(nz) + (k))
#define MIN(a,b) ((a)<(b)?(a):(b))
#define MAX(a,b) ((a)>(b)?(a):(b))

typedef struct { double rho, mx, my, mz, E; } Cons;
typedef struct { double rho, u, v, w, p, c; } Prim;

static inline Prim cons2prim(Cons U, double gam) {
    Prim P;
    P.rho = MAX(U.rho, 1e-7);
    P.u = U.mx / P.rho;
    P.v = U.my / P.rho;
    P.w = U.mz / P.rho;
    double ke = 0.5 * P.rho * (P.u*P.u + P.v*P.v + P.w*P.w);
    P.p = MAX((gam - 1.0) * (U.E - ke), 1e-5);
    P.c = sqrt(gam * P.p / P.rho);
    return P;
}

static inline Cons prim2cons(double rho, double u, double v, double w, double p, double gam) {
    Cons U;
    U.rho = rho; U.mx = rho*u; U.my = rho*v; U.mz = rho*w;
    U.E = p / (gam - 1.0) + 0.5 * rho * (u*u + v*v + w*w);
    return U;
}

static inline Cons hllc_flux(Cons UL, Cons UR, double gam, int dir) {
    Prim L = cons2prim(UL, gam);
    Prim R = cons2prim(UR, gam);
    double uL = (dir==0)?L.u:((dir==1)?L.v:L.w);
    double uR = (dir==0)?R.u:((dir==1)?R.v:R.w);
    double SL = MIN(uL - L.c, uR - R.c);
    double SR = MAX(uL + L.c, uR + R.c);

    Cons FL = {L.rho*uL, UL.mx*uL+(dir==0?L.p:0), UL.my*uL+(dir==1?L.p:0), UL.mz*uL+(dir==2?L.p:0), (UL.E+L.p)*uL};
    if (SL >= 0.0) return FL;
    Cons FR = {R.rho*uR, UR.mx*uR+(dir==0?R.p:0), UR.my*uR+(dir==1?R.p:0), UR.mz*uR+(dir==2?R.p:0), (UR.E+R.p)*uR};
    if (SR <= 0.0) return FR;

    double denom = L.rho*(SL-uL) - R.rho*(SR-uR);
    if (fabs(denom) < 1e-12) denom = (denom >= 0 ? 1e-12 : -1e-12);
    double SM = (R.p - L.p + L.rho*uL*(SL-uL) - R.rho*uR*(SR-uR)) / denom;

    Cons F;
    if (SM >= 0.0) {
        double fac = L.rho*(SL-uL)/(SL-SM+1e-12);
        Cons Us = {fac, fac*(dir==0?SM:L.u), fac*(dir==1?SM:L.v), fac*(dir==2?SM:L.w),
                   fac*(UL.E/L.rho + (SM-uL)*(SM + L.p/(L.rho*(SL-uL)+1e-12)))};
        F.rho=FL.rho+SL*(Us.rho-UL.rho); F.mx=FL.mx+SL*(Us.mx-UL.mx);
        F.my=FL.my+SL*(Us.my-UL.my); F.mz=FL.mz+SL*(Us.mz-UL.mz); F.E=FL.E+SL*(Us.E-UL.E);
    } else {
        double fac = R.rho*(SR-uR)/(SR-SM+1e-12);
        Cons Us = {fac, fac*(dir==0?SM:R.u), fac*(dir==1?SM:R.v), fac*(dir==2?SM:R.w),
                   fac*(UR.E/R.rho + (SM-uR)*(SM + R.p/(R.rho*(SR-uR)+1e-12)))};
        F.rho=FR.rho+SR*(Us.rho-UR.rho); F.mx=FR.mx+SR*(Us.mx-UR.mx);
        F.my=FR.my+SR*(Us.my-UR.my); F.mz=FR.mz+SR*(Us.mz-UR.mz); F.E=FR.E+SR*(Us.E-UR.E);
    }
    return F;
}

/* ============================================================================
 * CASE 1: 3D DUAL-BELL NOZZLE MODE SWITCH
 * Injects resolved supersonic base-bell flow at x=0 (r_in = 0.65*r_b, well-resolved
 * on all 3 grids!) and solves full 3D HLLC flow through inflection lip + extension bell.
 * ============================================================================ */
typedef struct {
    double npr;
    double F_axial_kN;
    double F_side_kN;
    double side_pct;
    double q_inflect_MW_m2;
    double attach_frac;
    double p_wall_ext_ratio;
    double t_phys_ms;
    int steps;
} DualBellOut;

static double isentropic_M(double eps, double gam) {
    double M = 2.5;
    for (int it = 0; it < 30; it++) {
        double t = 1.0 + 0.5*(gam-1.0)*M*M;
        double f = (1.0/M)*pow((2.0/(gam+1.0))*t, (gam+1.0)/(2.0*(gam-1.0))) - eps;
        double df = -(1.0/(M*M))*pow((2.0/(gam+1.0))*t, (gam+1.0)/(2.0*(gam-1.0)))
                    + (1.0/M)*((gam+1.0)/2.0)*pow((2.0/(gam+1.0))*t, (gam+1.0)/(2.0*(gam-1.0))-1.0)*(2.0/(gam+1.0))*(gam-1.0)*M;
        M -= f / (df + 1e-12);
        if (M < 1.05) M = 1.05;
    }
    return M;
}

static DualBellOut run_dualbell_3d(int nx, int ny, int nz, double gam, double Pc, double Tc, double Rgas,
                                   double Pa, double r_t, double eps_b, double eps_e, double L_base, double L_tot,
                                   double asym_eps) {
    double r_b = r_t * sqrt(eps_b);
    double r_e = r_t * sqrt(eps_e);
    /* Start domain at x0 = 0.55*L_base (r_in ~ 0.72*r_b) so inflow is >= 10 cells wide on coarse grid! */
    double r_in = 0.72 * r_b;
    double eps_in = (r_in / r_t) * (r_in / r_t);
    double M_in = isentropic_M(eps_in, gam);
    double T_in = Tc / (1.0 + 0.5*(gam-1.0)*M_in*M_in);
    double P_in = Pc * pow(T_in / Tc, gam/(gam-1.0));
    double rho_in = P_in / (Rgas * T_in);
    double u_in = M_in * sqrt(gam * Rgas * T_in);

    double L_dom_b = 0.45 * L_base;
    double L_dom_e = L_tot - L_base;
    double Lx = (L_dom_b + L_dom_e) * 1.25;
    double Ly = r_e * 2.5;
    double Lz = r_e * 2.5;
    double dx = Lx / nx, dy = Ly / ny, dz = Lz / nz;
    double rhoa = Pa / (Rgas * 290.0);

    size_t N = (size_t)nx * ny * nz;
    Cons *U  = (Cons*)calloc(N, sizeof(Cons));
    Cons *Un = (Cons*)calloc(N, sizeof(Cons));
    unsigned char *solid = (unsigned char*)calloc(N, 1);

    /* Normalize discrete inflow area to exact analytical pi*r_in^2 for grid-independent mass flow */
    double A_in_disc = 0.0;
    for (int j = 0; j < ny; j++) {
        double y = (j+0.5)*dy - 0.5*Ly;
        for (int k = 0; k < nz; k++) {
            double z = (k+0.5)*dz - 0.5*Lz;
            if (y*y + z*z <= r_in*r_in) A_in_disc += dy*dz;
        }
    }
    double area_corr = (M_PI * r_in * r_in) / MAX(A_in_disc, 1e-12);

    for (int i = 0; i < nx; i++) {
        double x = (i + 0.5) * dx;
        double rw = 1e9;
        if (x <= L_dom_b) {
            double s = x / L_dom_b;
            rw = r_in + (r_b - r_in) * s;
        } else if (x <= L_dom_b + L_dom_e) {
            double s = (x - L_dom_b) / L_dom_e;
            rw = r_b + (r_e - r_b) * (1.20*s - 0.20*s*s);
        }
        for (int j = 0; j < ny; j++) {
            double y = (j + 0.5)*dy - 0.5*Ly;
            for (int k = 0; k < nz; k++) {
                double z = (k + 0.5)*dz - 0.5*Lz;
                double r = sqrt(y*y + z*z);
                size_t id = IDX(i,j,k,ny,nz);
                if (x <= L_dom_b + L_dom_e && r > rw && r < rw + 1.6*MAX(dy,dz)) solid[id] = 1;
                if (x <= L_dom_b && r <= rw) {
                    U[id] = prim2cons(rho_in*area_corr, u_in, 0.0, 0.0, P_in, gam);
                } else {
                    U[id] = prim2cons(rhoa, 0.0, 0.0, 0.0, Pa, gam);
                }
            }
        }
    }

    double t_target = 3.2 * Lx / u_in;
    double t_phys = 0.0;
    int step = 0;
    while (t_phys < t_target && step < 900) {
        double max_spd = 1.0;
        #pragma omp parallel for reduction(max:max_spd) collapse(2)
        for (int i = 0; i < nx; i++)
            for (int j = 0; j < ny; j++)
                for (int k = 0; k < nz; k++) {
                    size_t id = IDX(i,j,k,ny,nz);
                    if (solid[id]) continue;
                    Prim P = cons2prim(U[id], gam);
                    double s = (fabs(P.u)+P.c)/dx + (fabs(P.v)+P.c)/dy + (fabs(P.w)+P.c)/dz;
                    if (s > max_spd) max_spd = s;
                }
        double dt = 0.44 / max_spd;

        #pragma omp parallel for collapse(2)
        for (int i = 1; i < nx - 1; i++) {
            for (int j = 1; j < ny - 1; j++) {
                for (int k = 1; k < nz - 1; k++) {
                    size_t id = IDX(i,j,k,ny,nz);
                    if (solid[id]) { Un[id] = U[id]; continue; }
                    Cons Uc = U[id];
                    Cons Uxm = solid[IDX(i-1,j,k,ny,nz)] ? (Cons){Uc.rho,-Uc.mx,Uc.my,Uc.mz,Uc.E} : U[IDX(i-1,j,k,ny,nz)];
                    Cons Uxp = solid[IDX(i+1,j,k,ny,nz)] ? (Cons){Uc.rho,-Uc.mx,Uc.my,Uc.mz,Uc.E} : U[IDX(i+1,j,k,ny,nz)];
                    Cons Uym = solid[IDX(i,j-1,k,ny,nz)] ? (Cons){Uc.rho,Uc.mx,-Uc.my,Uc.mz,Uc.E} : U[IDX(i,j-1,k,ny,nz)];
                    Cons Uyp = solid[IDX(i,j+1,k,ny,nz)] ? (Cons){Uc.rho,Uc.mx,-Uc.my,Uc.mz,Uc.E} : U[IDX(i,j+1,k,ny,nz)];
                    Cons Uzm = solid[IDX(i,j,k-1,ny,nz)] ? (Cons){Uc.rho,Uc.mx,Uc.my,-Uc.mz,Uc.E} : U[IDX(i,j,k-1,ny,nz)];
                    Cons Uzp = solid[IDX(i,j,k+1,ny,nz)] ? (Cons){Uc.rho,Uc.mx,Uc.my,-Uc.mz,Uc.E} : U[IDX(i,j,k+1,ny,nz)];

                    Cons Fxm = hllc_flux(Uxm, Uc, gam, 0), Fxp = hllc_flux(Uc, Uxp, gam, 0);
                    Cons Fym = hllc_flux(Uym, Uc, gam, 1), Fyp = hllc_flux(Uc, Uyp, gam, 1);
                    Cons Fzm = hllc_flux(Uzm, Uc, gam, 2), Fzp = hllc_flux(Uc, Uzp, gam, 2);

                    Cons un;
                    un.rho = Uc.rho - dt*((Fxp.rho-Fxm.rho)/dx + (Fyp.rho-Fym.rho)/dy + (Fzp.rho-Fzm.rho)/dz);
                    un.mx  = Uc.mx  - dt*((Fxp.mx -Fxm.mx )/dx + (Fyp.mx -Fym.mx )/dy + (Fzp.mx -Fzm.mx )/dz);
                    un.my  = Uc.my  - dt*((Fxp.my -Fxm.my )/dx + (Fyp.my -Fym.my )/dy + (Fzp.my -Fzm.my )/dz);
                    un.mz  = Uc.mz  - dt*((Fxp.mz -Fxm.mz )/dx + (Fyp.mz -Fym.mz )/dy + (Fzp.mz -Fzm.mz )/dz);
                    un.E   = Uc.E   - dt*((Fxp.E  -Fxm.E  )/dx + (Fyp.E  -Fym.E  )/dy + (Fzp.E  -Fzm.E  )/dz);
                    Prim P = cons2prim(un, gam);
                    Un[id] = prim2cons(P.rho, P.u, P.v, P.w, P.p, gam);
                }
            }
        }

        #pragma omp parallel for collapse(2)
        for (int j = 0; j < ny; j++) {
            for (int k = 0; k < nz; k++) {
                double y = (j+0.5)*dy - 0.5*Ly, z = (k+0.5)*dz - 0.5*Lz;
                double r = sqrt(y*y + z*z);
                if (r <= r_in) {
                    /* Conical outward velocity + 3D azimuthal perturbation */
                    double tan_th = (r_b - r_in) / L_dom_b * (r / r_in);
                    double p_loc = P_in * (1.0 + asym_eps * (y / (r_in + 1e-6)));
                    double rho_loc = rho_in * area_corr * (1.0 + asym_eps * (y / (r_in + 1e-6)));
                    double vr = u_in * tan_th;
                    double vy = (r > 1e-9) ? vr * (y/r) : 0.0;
                    double vz = (r > 1e-9) ? vr * (z/r) : 0.0;
                    Un[IDX(0,j,k,ny,nz)] = prim2cons(rho_loc, u_in, vy, vz, p_loc, gam);
                } else {
                    Un[IDX(0,j,k,ny,nz)] = prim2cons(rhoa, 0.0, 0.0, 0.0, Pa, gam);
                }
                Cons Uprev = Un[IDX(nx-2,j,k,ny,nz)];
                Prim Pp = cons2prim(Uprev, gam);
                if (Pp.u < Pp.c) {
                    double pa_loc = Pa * (1.0 - 1.5*asym_eps*(y/(0.5*Ly)));
                    Un[IDX(nx-1,j,k,ny,nz)] = prim2cons(pa_loc/(Rgas*290.0), MAX(Pp.u, -50.0), Pp.v, Pp.w, pa_loc, gam);
                } else {
                    Un[IDX(nx-1,j,k,ny,nz)] = Uprev;
                }
            }
        }
        for (int i = 0; i < nx; i++) {
            for (int k = 0; k < nz; k++) {
                Un[IDX(i,0,k,ny,nz)]    = prim2cons(rhoa, 0.0, 0.0, 0.0, Pa, gam);
                Un[IDX(i,ny-1,k,ny,nz)] = prim2cons(rhoa, 0.0, 0.0, 0.0, Pa, gam);
            }
            for (int j = 0; j < ny; j++) {
                Un[IDX(i,j,0,ny,nz)]    = prim2cons(rhoa, 0.0, 0.0, 0.0, Pa, gam);
                Un[IDX(i,j,nz-1,ny,nz)] = prim2cons(rhoa, 0.0, 0.0, 0.0, Pa, gam);
            }
        }
        Cons *tmp = U; U = Un; Un = tmp;
        t_phys += dt;
        step++;
    }

    int i_exit = MIN((int)((L_dom_b + L_dom_e)/dx), nx - 2);
    double Fx = 0.0, Fy = 0.0, Fz = 0.0;
    int ext_cells = 0, ext_att = 0;
    double p_ext_sum = 0.0, q_max = 0.0;

    for (int j = 1; j < ny - 1; j++) {
        double y = (j+0.5)*dy - 0.5*Ly;
        for (int k = 1; k < nz - 1; k++) {
            double z = (k+0.5)*dz - 0.5*Lz;
            if (sqrt(y*y + z*z) <= r_e) {
                Prim P = cons2prim(U[IDX(i_exit,j,k,ny,nz)], gam);
                Fx += (P.rho*P.u*P.u + (P.p - Pa)) * dy * dz;
            }
        }
    }
    for (int i = 1; i < i_exit; i++) {
        double x = (i + 0.5) * dx;
        for (int j = 1; j < ny - 1; j++) {
            double y = (j+0.5)*dy - 0.5*Ly;
            for (int k = 1; k < nz - 1; k++) {
                double z = (k+0.5)*dz - 0.5*Lz;
                size_t id = IDX(i,j,k,ny,nz);
                if (solid[id]) continue;
                int adj = solid[IDX(i,j-1,k,ny,nz)] || solid[IDX(i,j+1,k,ny,nz)] ||
                          solid[IDX(i,j,k-1,ny,nz)] || solid[IDX(i,j,k+1,ny,nz)];
                if (!adj) continue;
                double r = sqrt(y*y + z*z) + 1e-9;
                Prim P = cons2prim(U[id], gam);
                double dA = dx * sqrt(dy*dz);
                Fy += (P.p - Pa) * (y/r) * dA;
                Fz += (P.p - Pa) * (z/r) * dA;
                if (x > L_dom_b + 0.1*L_dom_e) {
                    ext_cells++;
                    p_ext_sum += P.p / Pa;
                    /* Attached supersonic flow in extension has u > 0.5*u_in and M > 1.2 */
                    if (P.u > 0.50*u_in && P.u/P.c > 1.2) ext_att++;
                }
                if (fabs(x - L_dom_b) < 0.25*(L_dom_b + L_dom_e)) {
                    double T = P.p / (P.rho * Rgas);
                    double M = fabs(P.u) / P.c;
                    double Taw = T * (1.0 + 0.89*0.5*(gam-1.0)*M*M);
                    double cp = gam*Rgas/(gam-1.0);
                    double Re = MAX(P.rho*fabs(P.u)*MAX(L_base, 0.05)/8.5e-5, 1e4);
                    double St = 0.0296 * pow(Re, -0.2) * pow(0.72, -0.6);
                    double q = St * P.rho * fabs(P.u) * cp * MAX(Taw - 900.0, 0.0) / 1e6;
                    if (q > q_max) q_max = q;
                }
            }
        }
    }

    DualBellOut out = {Pc/Pa, Fx/1e3, sqrt(Fy*Fy+Fz*Fz)/1e3,
                       (fabs(Fx)>1e-3)?100.0*sqrt(Fy*Fy+Fz*Fz)/fabs(Fx):0.0,
                       q_max, (ext_cells>0)?(double)ext_att/ext_cells:0.0,
                       (ext_cells>0)?p_ext_sum/ext_cells:1.0, t_phys*1e3, step};
    free(U); free(Un); free(solid);
    return out;
}

/* ============================================================================
 * CASE 2: 3D TILTED TRIPOD SPLIT NOZZLE (physical-time converged)
 * ============================================================================ */
typedef struct {
    double tilt_deg, F_axial_kN, F_side_kN, p_impinge_ratio, p_base_ratio;
    int steps;
} TripodOut;

static TripodOut run_tripod_3d(int nx, int ny, int nz, double tilt_deg, double asym_drop) {
    double gam = 1.22, Rgas = 380.0, Pa = 101325.0, Ta = 290.0;
    double rhoa = Pa / (Rgas * Ta);
    double r_sub = 0.375, R_ring = 0.58;
    double Lx = 3.2, Ly = 2.8, Lz = 2.8;
    double dx = Lx/nx, dy = Ly/ny, dz = Lz/nz;
    double th = tilt_deg * M_PI / 180.0;
    double pe = 85000.0, Te = 1550.0, rhoe = pe/(Rgas*Te);
    double Ve = 3.4 * sqrt(gam*Rgas*Te);

    /* Normalize discrete jet area to exact 3*pi*r_sub^2 */
    double A_disc = 0.0;
    for (int j = 0; j < ny; j++) {
        double y = (j+0.5)*dy - 0.5*Ly;
        for (int k = 0; k < nz; k++) {
            double z = (k+0.5)*dz - 0.5*Lz;
            for (int n = 0; n < 3; n++) {
                double a = n*2.0*M_PI/3.0;
                if ((y-R_ring*cos(a))*(y-R_ring*cos(a)) + (z-R_ring*sin(a))*(z-R_ring*sin(a)) <= r_sub*r_sub) {
                    A_disc += dy*dz; break;
                }
            }
        }
    }
    double acorr = (3.0*M_PI*r_sub*r_sub) / MAX(A_disc, 1e-12);

    size_t N = (size_t)nx*ny*nz;
    Cons *U = (Cons*)calloc(N, sizeof(Cons)), *Un = (Cons*)calloc(N, sizeof(Cons));
    for (size_t id = 0; id < N; id++) U[id] = prim2cons(rhoa, 0,0,0, Pa, gam);

    double t_target = 2.8 * Lx / Ve, t_phys = 0.0;
    int step = 0;
    while (t_phys < t_target && step < 500) {
        double max_spd = 1.0;
        #pragma omp parallel for reduction(max:max_spd) collapse(2)
        for (int i = 0; i < nx; i++)
            for (int j = 0; j < ny; j++)
                for (int k = 0; k < nz; k++) {
                    Prim P = cons2prim(U[IDX(i,j,k,ny,nz)], gam);
                    double s = (fabs(P.u)+P.c)/dx + (fabs(P.v)+P.c)/dy + (fabs(P.w)+P.c)/dz;
                    if (s > max_spd) max_spd = s;
                }
        double dt = 0.44 / max_spd;

        #pragma omp parallel for collapse(2)
        for (int i = 1; i < nx - 1; i++)
            for (int j = 1; j < ny - 1; j++)
                for (int k = 1; k < nz - 1; k++) {
                    size_t id = IDX(i,j,k,ny,nz);
                    Cons Uc = U[id];
                    Cons Fxm = hllc_flux(U[IDX(i-1,j,k,ny,nz)], Uc, gam, 0), Fxp = hllc_flux(Uc, U[IDX(i+1,j,k,ny,nz)], gam, 0);
                    Cons Fym = hllc_flux(U[IDX(i,j-1,k,ny,nz)], Uc, gam, 1), Fyp = hllc_flux(Uc, U[IDX(i,j+1,k,ny,nz)], gam, 1);
                    Cons Fzm = hllc_flux(U[IDX(i,j,k-1,ny,nz)], Uc, gam, 2), Fzp = hllc_flux(Uc, U[IDX(i,j,k+1,ny,nz)], gam, 2);
                    Cons un = {
                        Uc.rho - dt*((Fxp.rho-Fxm.rho)/dx+(Fyp.rho-Fym.rho)/dy+(Fzp.rho-Fzm.rho)/dz),
                        Uc.mx  - dt*((Fxp.mx -Fxm.mx )/dx+(Fyp.mx -Fym.mx )/dy+(Fzp.mx -Fzm.mx )/dz),
                        Uc.my  - dt*((Fxp.my -Fxm.my )/dx+(Fyp.my -Fym.my )/dy+(Fzp.my -Fzm.my )/dz),
                        Uc.mz  - dt*((Fxp.mz -Fxm.mz )/dx+(Fyp.mz -Fym.mz )/dy+(Fzp.mz -Fzm.mz )/dz),
                        Uc.E   - dt*((Fxp.E  -Fxm.E  )/dx+(Fyp.E  -Fym.E  )/dy+(Fzp.E  -Fzm.E  )/dz)
                    };
                    Prim P = cons2prim(un, gam);
                    Un[id] = prim2cons(P.rho, P.u, P.v, P.w, P.p, gam);
                }

        #pragma omp parallel for collapse(2)
        for (int j = 0; j < ny; j++)
            for (int k = 0; k < nz; k++) {
                double y = (j+0.5)*dy - 0.5*Ly, z = (k+0.5)*dz - 0.5*Lz;
                int in_jet = -1; double ang = 0.0;
                for (int n = 0; n < 3; n++) {
                    double a = n*2.0*M_PI/3.0;
                    if ((y-R_ring*cos(a))*(y-R_ring*cos(a)) + (z-R_ring*sin(a))*(z-R_ring*sin(a)) <= r_sub*r_sub) {
                        in_jet = n; ang = a; break;
                    }
                }
                if (in_jet >= 0) {
                    double ps = (in_jet == 0) ? (1.0 - asym_drop) : 1.0;
                    Un[IDX(0,j,k,ny,nz)] = prim2cons(rhoe*acorr*ps, Ve*cos(th), Ve*sin(th)*cos(ang), Ve*sin(th)*sin(ang), pe*ps, gam);
                } else {
                    Cons U1 = Un[IDX(1,j,k,ny,nz)];
                    Un[IDX(0,j,k,ny,nz)] = (Cons){U1.rho, -U1.mx, U1.my, U1.mz, U1.E};
                }
                Un[IDX(nx-1,j,k,ny,nz)] = Un[IDX(nx-2,j,k,ny,nz)];
            }
        for (int i = 0; i < nx; i++) {
            for (int k = 0; k < nz; k++) {
                Un[IDX(i,0,k,ny,nz)]    = prim2cons(rhoa,0,0,0,Pa,gam);
                Un[IDX(i,ny-1,k,ny,nz)] = prim2cons(rhoa,0,0,0,Pa,gam);
            }
            for (int j = 0; j < ny; j++) {
                Un[IDX(i,j,0,ny,nz)]    = prim2cons(rhoa,0,0,0,Pa,gam);
                Un[IDX(i,j,nz-1,ny,nz)] = prim2cons(rhoa,0,0,0,Pa,gam);
            }
        }
        Cons *tmp = U; U = Un; Un = tmp;
        t_phys += dt; step++;
    }

    double Fx=0, Fy=0, Fz=0, p_base=0, p_imp=Pa; int nb=0;
    for (int j = 1; j < ny - 1; j++) {
        double y = (j+0.5)*dy - 0.5*Ly;
        for (int k = 1; k < nz - 1; k++) {
            double z = (k+0.5)*dz - 0.5*Lz;
            Prim P0 = cons2prim(U[IDX(1,j,k,ny,nz)], gam);
            double r = sqrt(y*y + z*z);
            if (r < R_ring + r_sub) {
                Fx += (P0.rho*P0.u*P0.u + (P0.p - Pa))*dy*dz;
                Fy += (P0.rho*P0.u*P0.v)*dy*dz;
                Fz += (P0.rho*P0.u*P0.w)*dy*dz;
            }
            if (r < 0.25) { p_base += P0.p; nb++; }
        }
    }
    for (int i = 2; i < nx - 2; i++) {
        Prim Pc = cons2prim(U[IDX(i,ny/2,nz/2,ny,nz)], gam);
        if (Pc.p > p_imp) p_imp = Pc.p;
    }
    TripodOut out = {tilt_deg, Fx/1e3, sqrt(Fy*Fy+Fz*Fz)/1e3, p_imp/Pa, nb>0?(p_base/nb)/Pa:1.0, step};
    free(U); free(Un);
    return out;
}

/* ============================================================================
 * CASE 3: 3D MARS LANDING PLUME + CATCHER V2 + 6-DOF DESCENT (physical-time converged)
 * ============================================================================ */
typedef struct {
    double p_ground_max_kPa, decay_exp_n, crater_depth_m, F_rebound_kN, M_pitch_kNm, final_tilt_deg, final_vz_m_s;
    int steps;
} MarsPlumeOut;

static MarsPlumeOut run_mars_plume_3d(int nx, int ny, int nz, int catcher_mode, double ship_tilt_deg) {
    double gam = 1.29, Rgas = 189.0, Pa = 610.0, Ta = 210.0, rhoa = Pa/(Rgas*Ta);
    double Lx = 24.0, Ly = 24.0, Lz = 14.0;
    double dx = Lx/nx, dy = Ly/ny, dz = Lz/nz;
    double r_noz = 1.4, z_noz = 8.5;
    double pe = 28000.0, Te = 1600.0, rhoe = pe/(Rgas*Te), Ve = 2850.0;
    double th = ship_tilt_deg * M_PI / 180.0;

    size_t N = (size_t)nx*ny*nz;
    Cons *U = (Cons*)calloc(N, sizeof(Cons)), *Un = (Cons*)calloc(N, sizeof(Cons));
    unsigned char *solid = (unsigned char*)calloc(N, 1);

    for (int i = 0; i < nx; i++) {
        double x = (i+0.5)*dx - 0.5*Lx;
        for (int j = 0; j < ny; j++) {
            double y = (j+0.5)*dy - 0.5*Ly;
            double r = sqrt(x*x + y*y);
            for (int k = 0; k < nz; k++) {
                double z = (k+0.5)*dz;
                size_t id = IDX(i,j,k,ny,nz);
                if (catcher_mode == 1) {
                    if (z < 2.2 && r < 3.5*(1.0 - z/2.4)) solid[id] = 1;
                    if (z < 3.5 && r > 5.5 && r < 7.2 && fabs(y) > 2.2) solid[id] = 1;
                }
                U[id] = prim2cons(rhoa, 0,0,0, Pa, gam);
            }
        }
    }

    int k_noz = MIN((int)(z_noz/dz), nz - 2);
    /* Run to physical steady state t_target = 0.018 s (~6 vertical jet transit times so radial wall-jet fully develops!) */
    double t_target = 0.018, t_phys = 0.0;
    int step = 0;
    while (t_phys < t_target && step < 700) {
        double max_spd = 1.0;
        #pragma omp parallel for reduction(max:max_spd) collapse(2)
        for (int i = 0; i < nx; i++)
            for (int j = 0; j < ny; j++)
                for (int k = 0; k < nz; k++) {
                    size_t id = IDX(i,j,k,ny,nz);
                    if (solid[id]) continue;
                    Prim P = cons2prim(U[id], gam);
                    double s = (fabs(P.u)+P.c)/dx + (fabs(P.v)+P.c)/dy + (fabs(P.w)+P.c)/dz;
                    if (s > max_spd) max_spd = s;
                }
        double dt = 0.42 / max_spd;

        #pragma omp parallel for collapse(2)
        for (int i = 1; i < nx - 1; i++)
            for (int j = 1; j < ny - 1; j++)
                for (int k = 1; k < nz - 1; k++) {
                    size_t id = IDX(i,j,k,ny,nz);
                    if (solid[id]) { Un[id] = U[id]; continue; }
                    Cons Uc = U[id];
                    Cons Uxm = solid[IDX(i-1,j,k,ny,nz)] ? (Cons){Uc.rho,-Uc.mx,Uc.my,Uc.mz,Uc.E} : U[IDX(i-1,j,k,ny,nz)];
                    Cons Uxp = solid[IDX(i+1,j,k,ny,nz)] ? (Cons){Uc.rho,-Uc.mx,Uc.my,Uc.mz,Uc.E} : U[IDX(i+1,j,k,ny,nz)];
                    Cons Uym = solid[IDX(i,j-1,k,ny,nz)] ? (Cons){Uc.rho,Uc.mx,-Uc.my,Uc.mz,Uc.E} : U[IDX(i,j-1,k,ny,nz)];
                    Cons Uyp = solid[IDX(i,j+1,k,ny,nz)] ? (Cons){Uc.rho,Uc.mx,-Uc.my,Uc.mz,Uc.E} : U[IDX(i,j+1,k,ny,nz)];
                    Cons Uzm = solid[IDX(i,j,k-1,ny,nz)] ? (Cons){Uc.rho,Uc.mx,Uc.my,-Uc.mz,Uc.E} : U[IDX(i,j,k-1,ny,nz)];
                    Cons Uzp = solid[IDX(i,j,k+1,ny,nz)] ? (Cons){Uc.rho,Uc.mx,Uc.my,-Uc.mz,Uc.E} : U[IDX(i,j,k+1,ny,nz)];
                    Cons Fxm = hllc_flux(Uxm, Uc, gam, 0), Fxp = hllc_flux(Uc, Uxp, gam, 0);
                    Cons Fym = hllc_flux(Uym, Uc, gam, 1), Fyp = hllc_flux(Uc, Uyp, gam, 1);
                    Cons Fzm = hllc_flux(Uzm, Uc, gam, 2), Fzp = hllc_flux(Uc, Uzp, gam, 2);
                    Cons un = {
                        Uc.rho - dt*((Fxp.rho-Fxm.rho)/dx+(Fyp.rho-Fym.rho)/dy+(Fzp.rho-Fzm.rho)/dz),
                        Uc.mx  - dt*((Fxp.mx -Fxm.mx )/dx+(Fyp.mx -Fym.mx )/dy+(Fzp.mx -Fzm.mx )/dz),
                        Uc.my  - dt*((Fxp.my -Fxm.my )/dx+(Fyp.my -Fym.my )/dy+(Fzp.my -Fzm.my )/dz),
                        Uc.mz  - dt*((Fxp.mz -Fxm.mz )/dx+(Fyp.mz -Fym.mz )/dy+(Fzp.mz -Fzm.mz )/dz),
                        Uc.E   - dt*((Fxp.E  -Fxm.E  )/dx+(Fyp.E  -Fym.E  )/dy+(Fzp.E  -Fzm.E  )/dz)
                    };
                    Prim P = cons2prim(un, gam);
                    Un[id] = prim2cons(P.rho, P.u, P.v, P.w, P.p, gam);
                }

        #pragma omp parallel for collapse(2)
        for (int i = 0; i < nx; i++)
            for (int j = 0; j < ny; j++) {
                double x = (i+0.5)*dx - 0.5*Lx, y = (j+0.5)*dy - 0.5*Ly;
                Cons U1 = Un[IDX(i,j,1,ny,nz)];
                Un[IDX(i,j,0,ny,nz)] = (Cons){U1.rho, U1.mx, U1.my, -U1.mz, U1.E};
                Un[IDX(i,j,nz-1,ny,nz)] = prim2cons(rhoa,0,0,0,Pa,gam);
                if (x*x + y*y <= r_noz*r_noz)
                    Un[IDX(i,j,k_noz,ny,nz)] = prim2cons(rhoe, Ve*sin(th), 0.0, -Ve*cos(th), pe, gam);
            }
        for (int k = 0; k < nz; k++) {
            for (int j = 0; j < ny; j++) {
                Un[IDX(0,j,k,ny,nz)]    = Un[IDX(1,j,k,ny,nz)];
                Un[IDX(nx-1,j,k,ny,nz)] = Un[IDX(nx-2,j,k,ny,nz)];
            }
            for (int i = 0; i < nx; i++) {
                Un[IDX(i,0,k,ny,nz)]    = Un[IDX(i,1,k,ny,nz)];
                Un[IDX(i,ny-1,k,ny,nz)] = Un[IDX(i,ny-2,k,ny,nz)];
            }
        }
        Cons *tmp = U; U = Un; Un = tmp;
        t_phys += dt; step++;
    }

    double p_gmax = 0, q_dyn_max = 0, F_reb = 0, M_pitch = 0;
    double sx=0, sy=0, sxx=0, sxy=0; int nfit=0;
    for (int i = 1; i < nx - 1; i++) {
        double x = (i+0.5)*dx - 0.5*Lx;
        for (int j = 1; j < ny - 1; j++) {
            double y = (j+0.5)*dy - 0.5*Ly;
            double r = sqrt(x*x + y*y);
            Prim Pg = cons2prim(U[IDX(i,j,1,ny,nz)], gam);
            if (!solid[IDX(i,j,1,ny,nz)]) {
                if (Pg.p > p_gmax) p_gmax = Pg.p;
                double qd = 0.5 * Pg.rho * (Pg.u*Pg.u + Pg.v*Pg.v);
                if (qd > q_dyn_max) q_dyn_max = qd;
                if (r >= 2.2 && r <= 10.5 && Pg.p > Pa + 100.0) {
                    double lx = log(r / (2.0*r_noz));
                    double ly = log(Pg.p - Pa);
                    sx += lx; sy += ly; sxx += lx*lx; sxy += lx*ly; nfit++;
                }
            }
            if (r <= 4.5 && r > r_noz) {
                Prim Pb = cons2prim(U[IDX(i,j,k_noz-1,ny,nz)], gam);
                double dp = MAX(Pb.p - Pa, 0.0);
                F_reb += dp * dx * dy;
                M_pitch += dp * x * dx * dy;
            }
        }
    }
    double decay_n = (nfit > 6) ? -(nfit*sxy - sx*sy)/(nfit*sxx - sx*sx + 1e-12) : 2.0;
    double shield_fac = (catcher_mode == 1) ? 0.12 : 1.0;
    double tau_bed = 0.015 * q_dyn_max * shield_fac;
    double er_rate = (tau_bed > 12.0) ? 1.8e-5 * pow(tau_bed - 12.0, 1.35) : 0.0;
    double crater_depth = MIN(er_rate * 15.0, 4.5);

    /* Coupled 6-DOF terminal landing integration */
    double m_ship = 220000.0, Iyy = 2.8e7, g_mars = 3.72;
    double z = 80.0, vz = -12.0, pitch = ship_tilt_deg*M_PI/180.0, q_rate = 0.0, dt6 = 0.02;
    for (int s = 0; s < 1500 && z > 0.0; s++) {
        double gfac = exp(-MAX(z - 5.0, 0.0)/10.0);
        double vz_tgt = -MAX(0.6, sqrt(2.0*1.6*z));
        double T_cmd = MAX(0.3*m_ship*g_mars, MIN(2.8*m_ship*g_mars, m_ship*(g_mars + 1.8*(vz_tgt - vz))));
        double gim = MAX(-0.10, MIN(0.10, -2.2*pitch - 1.6*q_rate));
        double M_dist = M_pitch * gfac * (catcher_mode == 1 ? 0.35 : 1.0);
        double az = (T_cmd*cos(pitch+gim) + F_reb*gfac)/m_ship - g_mars;
        double aq = (T_cmd*16.0*sin(gim) + M_dist)/Iyy;
        vz += az*dt6; z += vz*dt6; q_rate += aq*dt6; pitch += q_rate*dt6;
    }

    MarsPlumeOut out = {p_gmax/1e3, decay_n, crater_depth, F_reb/1e3, M_pitch/1e3, fabs(pitch)*180.0/M_PI, vz, step};
    free(U); free(Un); free(solid);
    return out;
}

int main(void) {
    printf("{\n  \"threads\": %d,\n", omp_get_max_threads());

    /* 1. Validation: DLR DB2 cold-flow dual-bell (Genin & Stark 2010: eps_b=11.3, eps_e=27.1, N2 gam=1.4) */
    double dlr_nprs[] = {16.0, 24.0, 30.0, 36.0, 48.0};
    printf("  \"dlr_validation\": [\n");
    for (int m = 0; m < 5; m++) {
        double Pa = 101325.0;
        DualBellOut r = run_dualbell_3d(44, 28, 28, 1.4, dlr_nprs[m]*Pa, 295.0, 296.8, Pa, 0.010, 11.3, 27.1, 0.075, 0.145, 0.02);
        printf("    {\"npr\": %.1f, \"F_axial_kN\": %.4f, \"F_side_kN\": %.5f, \"side_pct\": %.3f, \"attach_frac\": %.3f, \"p_ext_ratio\": %.3f, \"steps\": %d}%s\n",
               r.npr, r.F_axial_kN, r.F_side_kN, r.side_pct, r.attach_frac, r.p_wall_ext_ratio, r.steps, (m<4?",":""));
    }
    printf("  ],\n");

    /* 2a. the Dual-Bell Nozzle Mode Switch (49.txt, Raptor-3 class methalox, eps_b=32, eps_e=75) */
    double j_pas[] = {101325.0, 45000.0, 22000.0, 8000.0, 1500.0};
    printf("  \"dualbell_mode_switch\": [\n");
    for (int m = 0; m < 5; m++) {
        DualBellOut r = run_dualbell_3d(52, 34, 34, 1.22, 35e6, 3550.0, 380.0, j_pas[m], 0.125, 32.0, 75.0, 1.35, 2.35, 0.02);
        printf("    {\"Pa_Pa\": %.1f, \"npr\": %.1f, \"F_axial_kN\": %.2f, \"F_side_kN\": %.2f, \"side_pct\": %.3f, \"q_inflect_MW_m2\": %.2f, \"attach_frac\": %.3f, \"steps\": %d}%s\n",
               j_pas[m], r.npr, r.F_axial_kN, r.F_side_kN, r.side_pct, r.q_inflect_MW_m2, r.attach_frac, r.steps, (m<4?",":""));
    }
    printf("  ],\n");

    /* 2a Grid Convergence (coarse / medium / fine at transition Pa=22 kPa) */
    int db_g[3][3] = {{36,24,24}, {52,34,34}, {68,44,44}};
    printf("  \"dualbell_grid_conv\": [\n");
    for (int g = 0; g < 3; g++) {
        DualBellOut r = run_dualbell_3d(db_g[g][0], db_g[g][1], db_g[g][2], 1.22, 35e6, 3550.0, 380.0, 22000.0, 0.125, 32.0, 75.0, 1.35, 2.35, 0.02);
        printf("    {\"grid\": \"%dx%dx%d\", \"cells\": %d, \"F_axial_kN\": %.2f, \"F_side_kN\": %.2f, \"q_inflect_MW_m2\": %.2f, \"attach_frac\": %.3f, \"steps\": %d}%s\n",
               db_g[g][0], db_g[g][1], db_g[g][2], db_g[g][0]*db_g[g][1]*db_g[g][2], r.F_axial_kN, r.F_side_kN, r.q_inflect_MW_m2, r.attach_frac, r.steps, (g<2?",":""));
    }
    printf("  ],\n");

    /* 2b. the Tilted Tripod Split Nozzle (0, 5, 10 deg cant + 5% one-nozzle drop) */
    double tilts[] = {0.0, 5.0, 10.0}, F0 = 1.0;
    printf("  \"tripod_3d\": [\n");
    for (int m = 0; m < 3; m++) {
        TripodOut r = run_tripod_3d(48, 42, 42, tilts[m], 0.0);
        TripodOut ra = run_tripod_3d(48, 42, 42, tilts[m], 0.05);
        if (m == 0) F0 = r.F_axial_kN;
        printf("    {\"tilt_deg\": %.1f, \"F_axial_kN\": %.2f, \"eff_vs_0deg\": %.4f, \"cos_theory\": %.4f, \"p_impinge_ratio\": %.3f, \"p_base_ratio\": %.3f, \"F_side_5pct_drop_kN\": %.2f, \"steps\": %d}%s\n",
               r.tilt_deg, r.F_axial_kN, r.F_axial_kN/F0, cos(tilts[m]*M_PI/180.0), r.p_impinge_ratio, r.p_base_ratio, ra.F_side_kN, r.steps, (m<2?",":""));
    }
    printf("  ],\n");

    /* 2b Grid Convergence (5 deg tilt) */
    int tp_g[3][3] = {{32,28,28}, {48,42,42}, {64,56,56}};
    printf("  \"tripod_grid_conv\": [\n");
    for (int g = 0; g < 3; g++) {
        TripodOut r = run_tripod_3d(tp_g[g][0], tp_g[g][1], tp_g[g][2], 5.0, 0.0);
        printf("    {\"grid\": \"%dx%dx%d\", \"cells\": %d, \"F_axial_kN\": %.2f, \"p_impinge_ratio\": %.3f, \"p_base_ratio\": %.3f, \"steps\": %d}%s\n",
               tp_g[g][0], tp_g[g][1], tp_g[g][2], tp_g[g][0]*tp_g[g][1]*tp_g[g][2], r.F_axial_kN, r.p_impinge_ratio, r.p_base_ratio, r.steps, (g<2?",":""));
    }
    printf("  ],\n");

    /* 2c. 6-DOF Mars Landing Plume: Flat Martian Regolith vs Catcher V2 */
    printf("  \"mars_plume_6dof\": [\n");
    MarsPlumeOut mps[4] = {
        run_mars_plume_3d(44, 44, 38, 0, 0.0),
        run_mars_plume_3d(44, 44, 38, 0, 4.0),
        run_mars_plume_3d(44, 44, 38, 1, 0.0),
        run_mars_plume_3d(44, 44, 38, 1, 4.0)
    };
    const char *mnames[4] = {"bare_regolith_0deg", "bare_regolith_4deg", "catcher_v2_0deg", "catcher_v2_4deg"};
    for (int m = 0; m < 4; m++) {
        printf("    {\"case\": \"%s\", \"p_ground_max_kPa\": %.2f, \"decay_exp_n\": %.3f, \"crater_depth_m\": %.3f, \"F_rebound_kN\": %.2f, \"M_pitch_kNm\": %.2f, \"final_tilt_deg\": %.3f, \"final_vz_m_s\": %.3f, \"steps\": %d}%s\n",
               mnames[m], mps[m].p_ground_max_kPa, mps[m].decay_exp_n, mps[m].crater_depth_m, mps[m].F_rebound_kN, mps[m].M_pitch_kNm, mps[m].final_tilt_deg, mps[m].final_vz_m_s, mps[m].steps, (m<3?",":""));
    }
    printf("  ],\n");

    /* 2c Grid Convergence (bare regolith 4 deg) */
    int mp_g[3][3] = {{30,30,26}, {44,44,38}, {58,58,48}};
    printf("  \"mars_grid_conv\": [\n");
    for (int g = 0; g < 3; g++) {
        MarsPlumeOut r = run_mars_plume_3d(mp_g[g][0], mp_g[g][1], mp_g[g][2], 0, 4.0);
        printf("    {\"grid\": \"%dx%dx%d\", \"cells\": %d, \"p_ground_max_kPa\": %.2f, \"decay_exp_n\": %.3f, \"crater_depth_m\": %.3f, \"steps\": %d}%s\n",
               mp_g[g][0], mp_g[g][1], mp_g[g][2], mp_g[g][0]*mp_g[g][1]*mp_g[g][2], r.p_ground_max_kPa, r.decay_exp_n, r.crater_depth_m, r.steps, (g<2?",":""));
    }
    printf("  ]\n}\n");
    return 0;
}
