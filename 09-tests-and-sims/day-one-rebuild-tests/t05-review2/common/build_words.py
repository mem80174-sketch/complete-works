import csv, json, os, re
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.dirname(H)
W = json.load(open(os.path.join(D, "private", "words_raw.json")))
HS = "111 hybrid store"; SC = "021 split cells"
M = {
"": ("convert excess heat to any other form of energy", SC+": results.json chip and filed; combos.json salt_loop"),
"": ("diverting things feed constantly on excess heat", SC+": system.py day host heat supply"),
"": ("self healing adjusting controlling loop", SC+": combos.json control_timing"),
"": ("as many loops as needed", SC+": graded zones in run_split.py"),
"": ("stores to fund things", SC+": storage cycle in system.py day; "+HS+": host duties"),
"": ("", SC+": results.json chip, filed, site"),
"": ("GPU number packing and qubit self feed from excess heat", SC+": combos.json rack_heat; number packing is a computing idea outside storage"),
"": ("new magnetism on the rack", SC+": combos.json ion_steering as an unmeasured gain"),
"": ("tiers in the building chain", SC+": results.json filed modes C, M, P"),
"": ("check the crystal unit", SC+": combos.json rack_heat"),
"": ("include new magnet improvements", SC+": combos.json ion_steering"),
"": ("trap separated light in cubes", "not modeled: light capture for the crystal unit, no storage path"),
"": ("sliding cube rooms with their own setups", "not modeled: crystal unit layout, no storage path"),
"": ("test hex, comb, hollow shapes and channels", HS+": combos.json hex_layers; "+SC+": combos.json chaos_loop"),
"": ("apply cube idea and diodes to everything", "not modeled: optical stray light idea"),
"": ("synergy with Bloom fuel cells", SC+": split.py oxide cell model"),
"": ("Bloom energy conversion", SC+": split.py oxide cell model"),
"": ("heat-activated split cells holding both or one and one, plus reverse", SC+": system.py arrange and day"),
"": ("ion trapping to open ion spaces where wanted", SC+": combos.json ion_steering"),
"": ("new magnetism for ion steering", SC+": combos.json ion_steering"),
"": ("log for full run", "instruction; followed by the combination screen"),
"card@15050": ("both heat types equally; all the mats for ion steering", SC+": results.json chip and hosts; combos.json ion_steering"),
"": ("both heat types equally; all the mats for ion steering", SC+": results.json chip and hosts; combos.json ion_steering"),
"": ("small and large items, heat recovery against cooling", SC+": combos.json scale"),
"": ("hold C for lawyer, file A and B", "filing decision; "+SC+": results.json filed"),
"": ("link that prompted the hybrid question", HS+": hybrid.py"),
"": ("hybrid of a store that holds more and one that releases faster", HS+": hybrid.py active and passive"),
"": ("add hybrid to the full run", "instruction; "+HS+": run_hybrid.py"),
"": ("full run with the added self-refilling lanes", "common/more_partners.py self-refilling lanes"),
"": ("run the battery and fuel inputs", HS+": combos.json super_battery, fuel_mix_buffer"),
"": ("separate physics rankings", "best combination searches in both combos.py"),
"": ("use the new stores with filed and unfiled things", "combination screen and both combos.py"),
"": ("meteorite layers, hybrid store and salt cooling together", HS+": combos.json hex_layers and cool_salt"),
"": ("include split cells with unfiled and filed things", "combination screen"),
"": ("host framing", SC+": run_split.py hosts"),
"": ("non secret examples tied to other inventions", SC+": run_split.py hosts; common/more_partners.py"),
"": ("add the hosts", SC+": run_split.py the hosts"),
"": ("air crane as a host", SC+": run_split.py air crane"),
"": ("hybrid stores want giant stationary or rarely moved ones", HS+": run_hybrid.py stationary grid, pulsed plant, container"),
"": ("vortex to force heat outward", SC+": combos.json vortex"),
"": ("static dampener or rod to catch charge", SC+": combos.json static_rod_W"),
"": ("GEM craft with power points", HS+": combos.json gem_body; craft details kept private"),
"": ("engine, battery and fuel tech for power", HS+": combos.json super_battery, fuel_mix_buffer; common/more_partners.py"),
"": ("fuel, batteries or engines for a 200 MPGe car", HS+": run_hybrid.py vehicle regen bursts"),
"": ("reach that car figure", HS+": combos.json car_mass_effect"),
"": ("wall to wheel explanation", "question about car shaping, outside storage"),
"": ("engine, battery and fuel tech together", "common/more_partners.py and both combos.py"),
"": ("copper to absorb and relay excess heat", SC+": combos.json ba_seed"),
"": ("add a battery or storage device", HS+": run_hybrid.py computing rack"),
"": ("many outside power sources", HS+": combos.json fuel_mix_buffer"),
"": ("external or internal batteries", HS+": run_hybrid.py hosts"),
"": ("heat helps conversion", SC+": results.json chem"),
"": ("excess heat to trigger a spark or chemical change", SC+": results.json chem; common/more_partners.py engine electric start"),
"": ("Dataplex using the newer energy things", HS+": run_hybrid.py computing rack; common/more_partners.py Dataplex hall"),
"": ("supercharged batteries", HS+": combos.json super_battery"),
"": ("replace oil for energy", "not modeled: a timeline question"),
"": ("every type of battery", "common/parts.py four battery types; "+SC+": six chemistries and sodium sulfur analog"),
"": ("vortex and pockets", SC+": combos.json vortex; "+HS+": combos.json pocket_buffer"),
"": ("short range uses", HS+": run_hybrid.py spider work unit short range"),
"": ("better battery to replace oil", HS+": combos.json super_battery"),
"": ("denser batteries", HS+": combos.json super_battery sweep"),
"": ("heat reuse at the hottest point", SC+": combos.json control_timing"),
"": ("with and without Syldrun", HS+": combos.json lookahead; "+SC+": combos.json control_timing"),
"": ("stronger shorter battery for liftoff", "common/more_partners.py liftoff boost"),
"": ("heat to power", SC+": results.json site"),
"": ("storage charged by extra heat", SC+": system.py day"),
"": ("super battery as a pod section", HS+": combos.json super_battery"),
"": ("battery pod warmed by engine heat", "common/more_partners.py engine heat warming the pod; "+SC+": combos.json als_bay"),
}
RULES = [
 (r"capacitor|supercap|super cap", "capacitor storage", HS+": hybrid.py"),
 (r"split cell|pn.?9c", "split cells", SC+": system.py"),
 (r"super.?batter", "super-battery", HS+": combos.json super_battery; "+SC+": combos.json als_bay"),
 (r"fuel cell|bloom", "fuel cell", SC+": run_split.py fuel mix solid oxide fuel cell"),
 (r"waste heat|excess heat|thermoelectric|heat (to|into)", "excess heat reuse", SC+": results.json hosts and chip"),
 (r"batter", "battery", HS+": run_hybrid.py"),
 (r"fuel", "fuel", HS+": combos.json fuel_mix_buffer"),
 (r"cool", "cooling", "common/more_partners.py cooling cases"),
 (r"heat", "heat", SC+": results.json hosts"),
]
with open(os.path.join(D, "WORDS-USED.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["id", "idea", "where_modeled_or_why_not", "source", "time_pt"])
    for r in W:
        t = (r["card"]+" "+r["text"]).strip
        if r["id"] in M: idea, where = M[r["id"]]
        else:
            idea = where = None
            if r["cat"] in ("design change/fix", "invention idea", "card answer") or "kw" in r["why"]:
                for pat, i2, w2 in RULES:
                    if re.search(pat, t, re.I): idea, where = i2, w2; break
            if idea is None:
                idea = r["cat"] or "message"
                if r["cat"] in ("instruction", "chat only"): where = "not modeled: process, filing or chat message with no storage design content"
                elif r["why"] == ["near"]: where = "not modeled: neighboring message about another invention"
                else: where = "not modeled: sibling invention detail outside these two stores"
        w.writerow([r["id"], idea, where, "+".join(r["why"]), r["time"]])
print(len(W))
