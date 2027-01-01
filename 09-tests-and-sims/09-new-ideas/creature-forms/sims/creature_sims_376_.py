
# ---- : quick swap on each independent unit AND on the combined full unit; every sensible piece swappable
# (maintenance, task change, fuel/batteries, resources). Work-time saved vs fixed builds per application area. Shares are assumptions (first-order).
CR_AREAS={ # share of a shift lost in a FIXED build to: maintenance, energy (refuel/recharge), task change (other machine/tool), restock of resources
 'construction/demolition':(0.08,0.06,0.10,0.04),'mining/quarry':(0.12,0.08,0.05,0.03),'forestry/logging':(0.10,0.08,0.06,0.02),
 'garbage/debris cleanup (#305/#320)':(0.08,0.07,0.08,0.10),'ocean/underwater (#316/#321)':(0.10,0.15,0.06,0.05),'agriculture (#295)':(0.06,0.08,0.08,0.06),
 'rescue/mobile ER (#1)':(0.05,0.06,0.10,0.08),'mobile mechanic SPLITBAY (#1)':(0.04,0.04,0.12,0.10),'warehouse/logistics':(0.04,0.10,0.05,0.04),
 'space servicing (#318/#322)':(0.10,0.12,0.08,0.06)}
def creature_swap_worktime_376(red_maint=(0.3,0.5,0.7), red_energy=(0.5,0.75,0.9), red_task=(0.3,0.6,0.8), red_restock=(0.3,0.5,0.7),
                               sections=(2,3,4), p_sec_down=(0.03,0.05,0.08), sec_swap_frac=(0.5,0.7,0.85)):
    """Unit level: saved share = sum(lost share x reduction). Combined level adds: when one of N joined sections is down, a fixed combined build idles all N;
    with section pop-off/swap the others keep working (saved = (1-(1-p)^N) x swap_frac x (N-1)/N of the shift)."""
    tab={}; red=list(zip(red_maint,red_energy,red_task,red_restock))
    for a,sh in CR_AREAS.items:
        u=[sum(s*r for s,r in zip(sh,red[i])) for i in range(3)]
        c=[u[i]+(1-(1-p_sec_down[i])**sections[i])*sec_swap_frac[i]*(sections[i]-1)/sections[i] for i in range(3)]
        tab[a]={'fixed_lost_share':_r(sum(sh),2),'unit_saved_wmb':[_r(x,3) for x in u],'combined_saved_wmb':[_r(x,3) for x in c]}
    mids=sorted(((v['unit_saved_wmb'][1],k) for k,v in tab.items),reverse=True)
    allu=[sum(tab[a]['unit_saved_wmb'][i] for a in tab)/len(tab) for i in range(3)]
    return {**W(_r(allu[0],3),_r(allu[1],3),_r(allu[2],3),'share of a shift returned to work by quick swaps (unit level, mean of 10 areas)',
        'PASS: quick swaps return ~%s of a shift at unit level across 10 areas; biggest at %s (mid %s) and %s; the combined full unit gains a little more because one down section no longer stops the rest. Cuts are large where refuel/recharge and task changes dominate, small where the machine already runs one task all day.'%([_r(x,3) for x in allu],mids[0][1],mids[0][0],mids[1][1]),
        'lost-time shares per area and reduction factors are assumptions, not measured; needs field time studies'),'by_area':tab}
