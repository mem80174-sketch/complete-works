import sys; sys.path.insert(0,'repo-path/legal/09-new-ideas/STEP4-SIM-LIBRARY')
import state_size_limits as Z, simlib as S
r=S.size_compliance_t3084u
L=[]; A=L.append
A('# Size and state-compliance study () — content only, not legal advice\n')
A('As of  | America/Los_Angeles. 100% the project. The question (, verbatim): "."\n')
A('Sources (PUBLIC): state statutes as summarized state-by-state (growtrucking.com, read Oct 16-21 2026), WASHTO Guide 2009 App. A/B, Caltrans CVC 35400, MCL 257.719 / MDOT T-1, MN DPS, CDOT; federal 23 CFR 658 (102 in width on the National Network, 80,000 lb GVW, 20,000/34,000 lb axles, bridge formula). Rows marked U are secondary and must be checked. Counsel / state permit offices confirm before any build.\n')
A('## 1. The key fact\n')
A('- A single self-propelled body (SPLITBAY, mobile mechanic / mobile ER, row #1 / #196) is a "single unit" vehicle. **40 ft is legal without a permit in all 50 states** (Georgia has no stated single-vehicle limit). **45 ft is legal in 25 states covering ~33% of people**; it is NOT legal as a truck in CA (the home state), FL, NY, PA, OH, MI, NJ, NC, VA, WA, AZ and others with a 40 ft limit.')
A('- Width 102 in (8.5 ft) and the closed height 11 ft 6 in pass in every state (height limits are 13.5-15 ft). The deployed width (~224 in) is only on the pad, not on the road.')
A('- A 45 ft bus or motor home is protected on the Interstate and allowed in most states, so a care (mobile ER) version that truly registers as a bus or motor home might use 45 ft — a counsel question, not assumed here.\n')
A('## 2. Length sweep for the single body (worst/mid/best overhead 12/10/8 ft for nose + ramp/equipment)\n')
A('| Length | States legal (no permit) | Share of US people | Bay length ft (w/m/b) | Fits a 22 ft crew-cab truck | Fits two 16 ft cars | Bridge-formula legal lb, 3 axles / 4 axles |')
A('|---|---|---|---|---|---|---|')
for x in r['by_length']:
    A(f"| {x['L_ft']} ft | {x['states']} | {x['pop_share']*100:.0f}% | {x['bay_ft']} | {['yes' if v else 'no' for v in x['fits_22ft_truck']]} | {['yes' if v else 'no' for v in x['fits_two_cars']]} | {int(x['legal_lb_3axle'])} / {int(x['legal_lb_4axle'])} |")
A('\nRead-out: 40 ft already fits every light vehicle (the bay is 28-32 ft); 45 ft only adds room for two small cars in the best case plus more side-bin volume. The share of people reachable without permits falls from 100% at 40 ft to 33% at 45 ft. The optimum for a national product is 40 ft; 45 ft is a regional or permitted version.\n')
A('## 3. Pros and cons of a 40 ft version (the question)\n')
A('**Pros (40 ft):** legal in all 50 states with no length permit, including California (the home state and the biggest market); every route including non-National-Network roads, cities and parking lots; tighter turning: first-order off-tracking (R - sqrt(R^2 - WB^2), wheelbase 0.65 x length) is [22, 23, 27]% less than 45 ft at 60/45/35 ft turn radius (worst/mid/best); lighter and cheaper (~8-11% less body); one design to sell nationally; easier insurance and fleet buying.')
A('**Cons (40 ft):** 5 ft less bay and bin length (~11%); fewer side bins / less stock per trip; two-car service in one setup is not possible; the filed PPA-1 text says about 45 ft, so a 40 ft-specific detail is new matter with a new date (counsel).')
A('**Pros (45 ft):** more bay and stock; matches the filed PPA-1 description; legal in 25 states (TX, CO, MN, MO, WI, TN, KY, LA, IA, OK, UT, ID, etc.). **Cons (45 ft):** not legal as a truck in 25 states (~67% of people) without permits; permits cost money and time per trip or per year and limit routes.\n')
A('## 4. State-compliant versions (one design family, three road lengths)\n')
groups={'40 ft (all 50 states)':Z.legal_states(40,11.5),'42 ft (adds IL)':[s for s in Z.legal_states(42,11.5) if s not in Z.legal_states(45,11.5)],'45 ft':Z.legal_states(45,11.5),'46-60 ft (VT 46, ND 50, MT 55, WY 60)':Z.legal_states(46,11.5)}
for k,v in groups.items: A(f'- **{k}:** {len(v)} states, {Z.pop_share(v)*100:.0f}% of people: {", ".join(sorted(v))}')
A('\n**Per-state table (single-unit length, height, source):**\n')
A('| State | Single unit | Height | 40 ft OK | 45 ft OK | Source |'); A('|---|---|---|---|---|---|')
for s,(su,h,p,src) in sorted(Z.STATES.items):
    A(f"| {s} | {str(su)+' ft' if su else 'no stated limit'} | {h} ft | yes | {'yes' if (su is None or su>=45) else 'no'} | {src} |")
A('\n## 5. All applicable items — size / compliance matrix (worst / mid / best) and recommended size per tier\n')
A('| Item | Road form | Worst | Mid | Best | C (least) | M | P (best) |'); A('|---|---|---|---|---|---|---|---|')
items=[
('SPLITBAY mobile mechanic / mobile ER (#1, #196; PPA-1)','single self-driving body','45 ft: 25 states, 33% of people; permits elsewhere','40 ft: 50 states, 100%','40 ft + extend-on-site work length 45-50 ft (open choice #251)','40 ft national','40 ft national + 45 ft version for the 25 states','40 ft drive / 45-50 ft on pad (#251) or two-section drive pair (#252)'),
('Closed box (CHOICE 203, still OPEN)','single body 102 in x 11.5 ft','45 ft as Project-tooling drew it: 25 states','40 ft: all 50','both lengths offered (keep all, )','40 ft','40 + 45 ft','40 ft + #251'),
('Trailer form ( msg 1 "trailers split in two")','semitrailer behind a tractor','53 ft: needs kingpin-to-rear-axle <=40 ft in CA (others 41-43 ft)','48 ft: guaranteed on the National Network in all states','53 ft with sliding tandems set per state','48 ft','53 ft, tandems set per state','53 ft + self-powered dolly; but a tractor conflicts with the "no truck needed" — single body preferred'),
('Giant creature units (large 20 t, mega 200 t) and #305 hex spider factory / #324 carrier sections','modules on trucks/trailers','mega as one piece: superload permits + escorts + route surveys in every state','modules <= 40 ft x 8.5 ft x <= 9.5 ft, <= ~44,000 lb payload: legal loads; mega = >= 10 loads','ISO 40 ft high-cube module size so the same piece rides truck, rail and ship','standard class (1.5 t) rides inside SPLITBAY','large class as 1 legal load per unit','mega as >= 10 self-joining modules (the pop-off sections )'),
('Campus modules (#197)','building modules','14-16 ft wide: permit + escorts + route survey in every state','12 ft wide: routine oversize permit','8.5 ft wide ISO-size: no permit','8.5 ft x 40 ft','12 ft x 40-60 ft (permit)','8.5 ft no-permit modules that join on site (fastest, cheapest moves)'),
('Water-tunnel segments (#321, ~12 ft bore)','segment pieces','full 12 ft ring = 12+ ft wide oversize','ring split into 4-6 pieces <= 8.5 ft: legal','same pieces fit rail cars','split segments','split segments','split segments + on-site ring assembly'),
('HelioMesh ground tracker / station power (#322)','equipment modules','oversize dish pieces','20/40 ft containers','40 ft high-cube containers','20 ft','40 ft','40 ft HC'),
('Tsunami / hurricane devices (#316, #320), HelioMesh sats, Sun Ring','not road vehicles','n/a (marine/space)','ship components in 40 ft modules','—','—','—','—'),
]
for it in items: A('| '+' | '.join(it)+' |')
A('\n## 6. Recommendation (optimal size)\n')
A('- **Optimal for SPLITBAY / mobile ER nationally: 40 ft** (legal everywhere, fits every light vehicle). **45 ft is optimal only for the 25 states that allow it** or for heavier-duty versions that need two-car or big-rig parts stock. Keep both ( keep-all rule); the combine recommends 40 ft as the default.')
A('- **Optimal module size for everything else that rides on roads: 40 ft x 8.5 ft x <= 9.5 ft (ISO high-cube)** — one size that is legal in all states, rail and ship.')
A('- **Do not use** 46-60 ft single bodies except as regional versions (VT, ND, MT, WY only; ~4% of people).')
A('- Open counsel questions: whether a self-driving split body can register as a bus/motor home for 45 ft; whether a self-driving trailing section (#252) counts as a trailer; new-matter status of any 40 ft-specific detail vs the filed ~45 ft PPA-1 text.\n')
A('Worst/mid/best caveats: state rows marked U are unverified; local roads can have lower posted limits; permits differ by state and change. Sim: LIB-size_compliance_ and LIB-closed_box_203_rev_.')
open('SIZE-COMPLIANCE-.md','w').write('\n'.join(L)+'\n'); print(len(L))
