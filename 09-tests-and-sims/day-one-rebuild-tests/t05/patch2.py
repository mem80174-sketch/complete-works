
p='111-hybrid-battery-and-capacitor-store/test_hybrid.py'
s=open(p).read()
old_start = s.index('class Cap:')
old_end = s.index('def simulate(')
s = s[:old_start] + '''VBUS = 48.0
NS_B = 15          # LFP cells in series for a 48 V bus
NS_C = 18          # 2.7 V supercapacitors in series for a 48 V bus

class Cap:
    """Supercapacitor bank on the 48 V bus: np parallel strings of NS_C cells."""
    def __init__(self, n, v_rated_cells=1):
        self.n = n
        self.C = SC["C_F"]*n/NS_C
        self.ESR = SC["ESR_ohm"]*NS_C/n
        self.V = VBUS*0.95
        self.mass = SC["mass_kg"]*n*NS_C*1.2
        self.T = T_AMB
        self.hA = 0.5*n*NS_C
        self.Cth = 900*SC["mass_kg"]*n*NS_C
        self.heat_J = 0.0
    def step(self, I, dt):
        self.V -= I*dt/self.C
        q = I*I*self.ESR
        self.heat_J += q*dt
        self.T += (q - self.hA*(self.T - T_AMB))*dt/self.Cth
        return self.V - I*self.ESR

''' + s[old_end:]
# battery: np parallel strings of NS_B cells
s = s.replace('''        self.R = cell["R_ohm"]/n          # n cells in parallel (series strings scale voltage; treat pack as parallel equivalent at cell voltage scaled)
        self.Q = cell["Ah"]*n
        self.soc = 0.8
        self.mass = cell["mass_kg"]*n*PACK_FACTOR
        self.T = T_AMB
        self.hA = HA_PC*n*hA_scale*(cell["mass_kg"]/PC["mass_kg"])**0.67
        self.Cth = CP*cell["mass_kg"]*n''','''        self.R = cell["R_ohm"]*NS_B/n     # n parallel strings of NS_B cells on the 48 V bus
        self.Q = cell["Ah"]*n
        self.soc = 0.8
        self.mass = cell["mass_kg"]*n*NS_B*PACK_FACTOR
        self.T = T_AMB
        self.hA = HA_PC*n*NS_B*hA_scale*(cell["mass_kg"]/PC["mass_kg"])**0.67
        self.Cth = CP*cell["mass_kg"]*n*NS_B''')
s = s.replace('''    def step(self, I, dt):
        # I > 0 discharge
        self.soc -= I*dt/3600.0/self.Q
        q = I*I*self.R
        self.heat_J += q*dt
        self.T += (q - self.hA*(self.T - T_AMB))*dt/self.Cth
        return ocv_lfp(self.soc) - I*self.R''','''    def ocv(self):
        return NS_B*ocv_lfp(self.soc)
    def step(self, I, dt):
        # I > 0 discharge
        self.soc -= I*dt/3600.0/self.Q
        q = I*I*self.R
        self.heat_J += q*dt
        self.T += (q - self.hA*(self.T - T_AMB))*dt/self.Cth
        return self.ocv() - I*self.R''')
s = s.replace('Vb_oc = ocv_lfp(b.soc)', 'Vb_oc = b.ocv()')
# refill control: proportional to deficit, limited
s = s.replace('''            if c.V < 2.7*0.95 and P < d["P_hi"]*0.99:
                P_b_target = d["P_avg"] + 0.2*d["P_avg"]''','''            Vtop = VBUS*0.95
            if c.V < Vtop and P < d["P_hi"]*0.99:
                deficit = 0.5*c.C*(Vtop**2 - c.V**2)          # J
                t_rest = max(d["period"] - d["tp"], 0.1)
                P_b_target = d["P_avg"] + deficit/t_rest/ETA_C''')
s = s.replace('if c.V < 2.7*0.5:', 'if c.V < VBUS*0.5:')
s = s.replace('''            I_cell_peak = r["Ib_peak"]/nb''','''            I_cell_peak = r["Ib_peak"]/nb''')
s = s.replace('nc_options = [0] if kind == "battery" else [1, 2, 3, 4, 6, 8, 12, 16, 24, 32, 48, 64, 96, 128]',
              'nc_options = [0] if kind == "battery" else [1, 2, 3, 4, 6, 8, 12, 16, 24, 32, 48, 64]')
open(p,'w').write(s)
print('ok')
