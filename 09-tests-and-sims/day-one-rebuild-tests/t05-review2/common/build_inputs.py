import csv, os, sys, re
H0 = os.path.dirname(os.path.abspath(__file__)); D0 = os.path.dirname(H0)
sys.path.insert(0, H0)
from parts import BATT, FAST, P
def w(path, rows):
    with open(path, "w", newline="") as f:
        c = csv.writer(f); c.writerow(["input", "value", "range", "source", "kind"]); c.writerows(rows)
h = []
for k, b in BATT.items:
    h.append([b["name"], f'{b["Whkg"]:.0f} Wh/kg, {b["R"]*1000:g} mOhm, {b["c_cont"]:g}C cont, {b["c_pulse"]:g}C pulse, {b["cycles"]} cycles, USD {b["price"]:g}/kWh', "", b["src"], "public datasheet with noted assumptions"])
for k, f in FAST.items:
    h.append([f["name"], f'{f["Whkg"]:.1f} Wh/kg usable, {f["R"]*1000:g} mOhm, {f["Ipk"]:g} A peak, USD {f["price"]:g}/kWh', "price x0.1 to x1", f["src"], "public datasheet with noted assumptions"])
h += [
["battery pack mass factor", "1.35", "", "typical cell share 0.7 to 0.8", "assumed"],
["capacitor pack mass factor", "1.58", "1.2 to 1.58", "Maxwell BMOD0165 13.5 kg over 18 cells of 0.475 kg", "public"],
["usable depth of discharge", "0.8", "", "EVE LF105 recommended 10 to 90 percent", "public"],
["converter efficiency", "0.97", "0.97 to 0.99", "INFY POWER LBC1K5180G", "public"],
["converter mass", "0.48 kg/kW", "0.1 to 0.48", "INFY POWER LBC1K5180G 30 kg for 62.5 kW", "public"],
["converter price", "$80/kW", "", "", "assumed"],
["pack cooling", "2 W/K per kg", "0.5 to 5", "", "assumed"],
["allowed temperature rise", "20 K", "", "", "assumed"],
["fade activation energy", "31.7 kJ/mol", "", "Wang et al. 2011", "public"],
["electricity price", "$0.10/kWh", "", "", "assumed"],
["life horizon", "15 years", "", "", "assumed"],
["filed walk", "1 kW average, 1 h, ratio 1 to 100, pulses 0.1 to 600 s", "", "filing T/44.txt:1027-1299", "filed (optional-chosen)"],
["host duty profiles", "see run_hybrid.py HOSTS and common/more_partners.py", "", "hosts named in filing and the messages; shapes chosen here", "assumed"],
["split cell cost", "$2400/kW", "$841 to $2400", "Applied Energy 2021 expert median for 250 kW SOFC", "public"],
["aluminum-sulfur pack", "150 to 400 Wh/kg, 1 to 10C", "swept", "Nature 2022 Al-S cell; pack figures unknown", "assumed"],
["cooling add-on cost", "5 percent mass and $20/kWh each", "", "", "assumed"],
["controller draw", "5 W", "", "", "assumed"],
]
w(os.path.join(D0, "111-hybrid-battery-and-capacitor-store", "inputs.csv"), h)
src = open(os.path.join(D0, "021-heat-activated-split-cells", "run_split.py")).read
hosts = re.findall(r'\("([^"]+)",\s*([\d.]+),\s*([\d.]+),\s*([\d.]+),\s*([\d.]+)\)', src)
s = [
["gas thermodynamics", "NASA7 polynomials", "", "NASA Glenn", "public"],
["solid thermodynamics", "see split.py COND", "", "NIST-JANAF and standard tables", "public"],
["oxide cell resistance", "0.25 ohm cm2 at 800 C; ceria 0.5 at 650 C", "", "typical planar solid oxide cells", "public typical"],
["proton cell resistance", "0.25 ohm cm2 at 600 C, 0.6 eV", "", "anchored to Duan 2019 RePCEC above 75 percent", "calibrated to public"],
["proton faradaic efficiency", "0.95", "0.90 to 0.98", "Duan 2019", "public"],
["iron bed loss", "0.35 ohm cm2 at 550 C", "x0 to x1", "OSTI 2418255 iron-air 82.9 percent", "calibrated to public"],
["other metal bed loss", "1.5 ohm cm2 at 550 C", "", "Zhao Mo-air 61.7 percent at 550 C; W and Ni take the same", "calibrated for Mo, assumed for W and Ni"],
["current density", "0.1 A/cm2", "0.05 to 0.4", "", "assumed"],
["auxiliary load", "open 3 percent, sealed 1 percent", "", "", "assumed"],
["converter efficiency", "0.98", "", "", "assumed"],
["metal utilization", "0.5", "", "", "assumed"],
["structure mass", "1 kg per kg metal", "", "", "assumed"],
["oxygen vessel", "25 wt percent", "", "", "assumed"],
["hydrogen storage", "5 wt percent", "", "typical metal hydride or tank", "assumed"],
["stack mass", "10 kg/m2", "", "", "assumed"],
["insulation", "0.1 m, 0.03 W/m K, 20 percent bridging", "0.05 to 0.2 m; 0.02 to 0.05", "microporous insulation", "assumed"],
["stack volume", "250 Wh/L, 2 kg/L", "", "", "assumed"],
["heat store", "250 kJ/kg", "199 to 482", "chloride eutectic and metal phase-change data", "public"],
["LFP baseline", "92 percent round trip", "", "Tesla Megapack 2 XL", "public"],
["thermoelectric baseline", "5.2 percent at 300/30 C", "", "TEGpro TGPR-10W4V-40S", "public"],
["organic Rankine baseline", "half of Carnot, capped at 320 C", "", "Turboden 16.5 percent on 180 C water", "fitted to public"],
["sodium sulfur analog", "87 percent DC at 320 C", "", "NGK NAS", "public"],
["stack cost", "$2400/kW plus $20/kWh", "$841 to $2400", "Applied Energy 2021", "public with assumed storage cost"],
["ion steering gain", "1 to 10", "swept", "no measured value", "unmeasured"],
["salt loop efficiency", "0.62 to 0.79", "swept", "earlier salt loop range", "assumed"],
]
for n, T, hr, Q, kwh in hosts:
    s.append(["host: "+n, f"{T} C, {hr} h/day, {Q} kW exhaust, {kwh} kWh store", "", "draft host tables 6.11 to 6.16; figures chosen here", "assumed"])
w(os.path.join(D0, "021-heat-activated-split-cells", "inputs.csv"), s)
print(len(h), len(s), len(hosts))
