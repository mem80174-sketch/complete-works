
# ---------------- loader fix (): the row #325 (, project-tooling-share- msgs 1, 3-4, Aug 26 2026): solve hunger in place
# ("without relocating many people"), accounting for climate shifts, with a switch for "human politics and wants removed". First-order; not a forecast.
def hunger_insitu_325(gap_share=1.0, climate_yield=(-0.15,-0.08,-0.03), fit_crop_gain=(0.10,0.15,0.20), storage_gain=(0.05,0.08,0.12),
                      politics_loss=(0.35,0.25,0.15), logistics=(0.70,0.80,0.90)):
    """Share of today's hunger gap closed in place. Supply change = climate shift + climate-fit crops + less storage loss; delivered = supply x logistics x (1 - politics loss).
    Switch: politics removed (the msgs 3-4) sets politics loss to 0."""
    on=[]; off=[]
    for i in range(3):
        sup=max(0.0,1+climate_yield[i]+fit_crop_gain[i]+storage_gain[i])
        d_on=min(1.0,sup*logistics[i]*(1-politics_loss[i])); d_off=min(1.0,sup*logistics[i])
        on.append(d_on); off.append(d_off)
    return {**W(_r(on[0],2),_r(on[1],2),_r(on[2],2),'share of the hunger gap closed in place, politics as they are (switch ON)',
        'PASS (pointer): in-place steps close ~%s of the gap with politics as they are and ~%s with politics removed (the switch); the gap between the two is the politics share. No mass relocation needed in this model.'%([_r(x,2) for x in on],[_r(x,2) for x in off]),
        'all shares assumed; PUBLIC anchors: FAO post-harvest loss ~13-14%%; climate yield shifts from IPCC ranges; not a forecast'),'politics_removed_wmb':[_r(x,2) for x in off]}
