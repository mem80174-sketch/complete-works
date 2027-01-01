# - adds: the engine sketch / chamber / photo shape. First-order geometry + rule checks only.
# No sizes invented: all outputs are ratios. EXAMPLE inputs are marked NOT the. Not a run, not a loop.
import math, json
OUT={}
def hexagon_vs_capsule:
    # equal cross-section area A=1: wetted perimeter P and hydraulic diameter Dh=4A/P (pure geometry)
    hexP = math.sqrt(8*math.sqrt(3))            # regular hexagon, area 1
    circP = 2*math.sqrt(math.pi)
    res={}
    for ar in (1.0,2.0,4.0):  # capsule (stadium) straight-length/diameter ratio: EXAMPLE inputs, NOT the
        # stadium area = pi r^2 + 2r*L, L=ar*2r -> area = r^2(pi+4ar); perimeter = 2pi r + 2L
        r=1/math.sqrt(math.pi+4*ar); P=2*math.pi*r+4*ar*r; res[f'capsule_L/D={ar}']={'P':round(P,4),'Dh':round(4/P,4)}
    res['hexagon']={'P':round(hexP,4),'Dh':round(4/hexP,4)}; res['circle_ref']={'P':round(circP,4),'Dh':round(4/circP,4)}
    return res
def ring_fit:
    # First-order pointer only. Single-ring layout is an EXAMPLE, NOT the placement.
    #  the words, not a count taken off the doodle: ;
    #  best / 3 or the best amount / 3 or more, NOT 3 is best.
    # 4 or best amount / 4 or more. 3-9 or best amount / 3-9 or more. Run will figure out best.
    # N=3, N=4, N=9 in the example table are EXAMPLE ring counts, NOT the placement.
    # Do not invent a locked total from 12 vs 6/2/6. Do not invent any further count from the drawing. 8 is still not the written number.
    # Do NOT execute this module as a run. Label fix only.
    def d_over_D(N):
        s=math.sin(math.pi/N)
        return round(s/(1+s),4)
    return {
        'his_written_engine_per_hole_or_best': {
            'big': '3-9 or best amount / 3-9 or more (); sketch maybe 3-9.or more kept',
            'small': '3 or best / 3 or the best amount / 3 or more (); sketch kept; NOT 3 is best',
            'mid_engines_per_hole': '4 or best amount / 4 or more (); sketch kept; NOT 4 is best',
            'mid_grouping_holes': '2 mid (); also 6 large, 6 small; 12 holes under the rocket; both kept, no locked total',
        },
        'example_ring_d_over_D_EXAMPLE_NOT_HIS': {
            'N=3_EXAMPLE_NOT_HIS': d_over_D(3),
            'N=4_EXAMPLE_NOT_HIS': d_over_D(4),
            'N=9_EXAMPLE_NOT_HIS': d_over_D(9),
        },
        'note': 'single-ring N=3,4,9 table is an EXAMPLE, NOT the placement.  the hole counts, the words not a doodle count taken by me: ; each contains a cluster of the engines. Small 3 or best / 3 or the best amount / 3 or more, NOT 3 is best. Mid 4 or best amount / 4 or more. Large 3-9 or best amount / 3-9 or more. Run will figure out best. 6 large, 6 small, 2 mid, and 12 are  numbers. 8 is still not the written number. noted both 12 holes and 6 large, 2 mid, 6 small; both kept; do not invent a locked total. Do not invent any further count from the drawing. Do not lock a best.',
    }
def photo_shape:
    # revolve the measured right-half photo profile (pixel stations, ratios only) -> V, S, sphericity-type quotient
    prof=[(0,455),(220,475),(370,540),(450,700),(505,860),(535,905),(535,980),(280,980),(285,1850),(330,1860),
          (330,2580),(335,2680),(290,2780),(260,2860),(200,2915),(0,2930)]   # (half-width px, y px) photo-measured, side tab/button omitted (not axisymmetric)
    H=2930-455; V=0; S=0
    for (r1,y1),(r2,y2) in zip(prof,prof[1:]):
        h=abs(y2-y1); V+=math.pi*h*(r1*r1+r1*r2+r2*r2)/3; S+=math.pi*(r1+r2)*math.hypot(r2-r1,h)
    V/=H**3; S/=H**2
    q=36*math.pi*V*V/S**3   # =1 for a sphere
    return {'V_over_H3':round(V,5),'S_over_H2':round(S,5),'isoperimetric_quotient':round(q,4),
            'note':'outside shape; INSIDE version = same outline as a cavity, wall thickness NOT measured / NOT the'}
def chamber_energy_rule:
    # rule check for the chamber between hex shafts and top connection: coolant, fuel method, air making electricity, whatever fits
    return {'rule':'E_out <= E_in for every chamber use; heat removed by coolant + electricity made + fuel prep energy <= heat/energy put in; no over-unity',
            'status':'rule_check only; real chamber numbers need_sim (no sizes on record)'}
OUT['hex_vs_capsule']=hexagon_vs_capsule; OUT['ring_fit']=ring_fit; OUT['photo_shape']=photo_shape; OUT['chamber_rule']=chamber_energy_rule
if __name__=='__main__': print(json.dumps(OUT,indent=1))
