"""Real product data for the hybrid store. Sources listed per entry."""
import math

# Battery cells. R is DC resistance. c_cont = continuous C-rate, c_pulse = short pulse C-rate (<=10 s).
BATT = {
 "LFP_E": dict(name="EVE LF105 LFP energy cell", Ah=105.0, V=3.2, kg=1.98, R=0.00075, c_cont=1.0, c_pulse=3.0,
               c_chg=1.0, cycles=3500, price=81.0, vmin=2.5,
               src="EVE LF105 spec: 105 Ah, 3.2 V, 1980 g, AC <=0.5 mOhm (DC taken 1.5x, assumed), 1C cycle test 3500 cycles, 3C max discharge; price BNEF 2025 LFP pack $81/kWh"),
 "NMC_E": dict(name="Samsung INR21700-50E energy cell", Ah=4.9, V=3.6, kg=0.069, R=0.035, c_cont=2.0, c_pulse=3.0,
               c_chg=1.0, cycles=500, price=128.0, vmin=2.5,
               src="Samsung 50E: 4.9 Ah, 3.6 V, 69 g, 35 mOhm, 9.8 A continuous, 14.7 A pulse, 500 cycles; price BNEF 2025 NMC pack $128/kWh"),
 "LFP_P": dict(name="A123 ANR26650M1-B LFP power cell", Ah=2.5, V=3.3, kg=0.076, R=0.010, c_cont=20.0, c_pulse=48.0,
               c_chg=4.0, cycles=4000, price=200.0, vmin=2.0,
               src="A123 ANR26650M1-B sheet: 2.5 Ah, 3.3 V, 76 g, 50 A continuous, 120 A 10 s, 10 A charge, >4000 cycles; DC 10 mOhm from A123 26650 sheet; price assumed"),
 "LTO": dict(name="Toshiba SCiB 23 Ah LTO cell", Ah=23.0, V=2.3, kg=0.55, R=0.0012, c_cont=8.0, c_pulse=18.9,
             c_chg=8.0, cycles=20000, price=400.0, vmin=1.5,
             src="Toshiba SCiB 23 Ah: 2.3 V, 550 g, 1000 W 10 s in and out, 20000 cycles; R derived from 1000 W to 1.5 V; continuous 8C and price assumed"),
}
for b in BATT.values():
    b["Wh"] = b["Ah"]*b["V"]
    b["Whkg"] = b["Wh"]/b["kg"]

FAST = {
 "SC100": dict(name="Maxwell BCAP0100 100 F supercapacitor", C=100.0, Vmax=2.7, Vmin=1.35, R=0.008, kg=0.0211,
               Ipk=61.0, Irms=10.0, cycles=500000, price=17000.0, fam="SC",
               src="Maxwell BCAP0100 P270 S19: 100 F, 2.7 V, 8 mOhm DC, 21.1 g, 61 A peak, 10 A continuous, 500000 cycles"),
 "SC3000": dict(name="Maxwell BCAP3000 3000 F supercapacitor", C=3000.0, Vmax=2.7, Vmin=1.35, R=0.00015, kg=0.475,
                Ipk=2300.0, Irms=170.0, cycles=1000000, price=17000.0, fam="SC",
                src="Maxwell BCAP3000 P270 K04: 3000 F, 2.7 V, 0.15 mOhm DC, 475 g, 2300 A peak, 170 A rms, 1000000 cycles; price Electronics 2023, 12, 2465 Table 4 ($17056/kWh)"),
 "LIC3300": dict(name="JM Energy ULTIMO CPP3300S lithium-ion capacitor", C=3300.0, Vmax=3.8, Vmin=2.2, R=0.0010,
                 kg=0.5*3300*(3.8**2-2.2**2)/3600/13.0, Ipk=360.0, Irms=60.0, cycles=100000, price=8000.0, fam="LIC",
                 src="JM Energy ULTIMO CPP3300S: 3300 F, 3.8 to 2.2 V, 1.0 mOhm DC, 13 Wh/kg; current limits, life and price assumed"),
 "LIC220": dict(name="CAP-XX LY13R8 220 F lithium-ion capacitor", C=220.0, Vmax=3.8, Vmin=2.5, R=0.070, kg=0.0097,
                Ipk=17.4, Irms=3.0, cycles=250000, price=8000.0, fam="LIC",
                src="CAP-XX LY13R816025M227R-L: 220 F, 3.8 to 2.5 V, 70 mOhm DC, 9.7 g, 17.4 A pulse, 250000 cycles; rms and price assumed"),
}
for f in FAST.values():
    f["J"] = 0.5*f["C"]*(f["Vmax"]**2-f["Vmin"]**2)
    f["Wh"] = f["J"]/3600
    f["Whkg"] = f["Wh"]/f["kg"]
    f["Vmid"] = math.sqrt((f["Vmax"]**2+f["Vmin"]**2)/2)

P = dict(
    pack_b=1.35,      # pack kg per cell kg, assumed (typical 0.7 to 0.8 cell share)
    pack_c=1.58,      # Maxwell BMOD0165 48 V module 13.5 kg over 18 x 0.475 kg cells
    dod=0.8,          # EVE recommended 10 to 90 percent SOC
    conv_eta=0.97,    # INFY POWER LBC1K5180G full load >=97 percent
    conv_kg_kw=30/62.5,
    conv_usd_kw=80.0, # assumed
    hA_per_kg=2.0,    # W/K per kg of cells, liquid-cooled pack, assumed
    dT_max=20.0,      # allowed mean rise, assumed
    T_amb=25.0,
    Ea=31700.0,       # Wang et al. 2011 LFP fade activation energy J/mol
    elec=0.10,        # $/kWh assumed
    years=15,
)
