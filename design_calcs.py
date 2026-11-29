"""Re-compute the design in the project report (chapter 3) and check the test data (chapter 4).

Prints each quantity as the report gives it and as re-computed here, and marks the ones that differ.
Standard library only. Run it from the repository folder:

    python design_calcs.py
"""

import csv
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
PI = math.pi

# Standard Wire Gauge (SWG) diameters in mm, gauges 14 to 36.
SWG = {14: 2.032, 15: 1.829, 16: 1.626, 17: 1.422, 18: 1.219, 19: 1.016, 20: 0.914, 21: 0.813, 22: 0.711,
       23: 0.610, 24: 0.559, 25: 0.508, 26: 0.457, 27: 0.417, 28: 0.376, 29: 0.345, 30: 0.315, 31: 0.295,
       32: 0.274, 33: 0.254, 34: 0.234, 35: 0.213, 36: 0.193}


def nearest_swg(d_mm):
    return min(SWG, key=lambda g: abs(SWG[g] - d_mm))


rows = []


def check(section, quantity, report, ours, unit="", note="", tol=0.02):
    """Record one line. Numbers within 2% (or a matching text value) count as agreeing."""
    if report == "-":
        rows.append((section, quantity, report, ours, unit, "info", note))
        return
    if isinstance(report, (int, float)) and isinstance(ours, (int, float)):
        same = abs(report - ours) <= tol * max(abs(ours), 1e-12)
    else:
        same = str(report) == str(ours)
    rows.append((section, quantity, report, ours, unit, "ok" if same else "DIFFERS", note))


def fmt(x):
    if isinstance(x, float):
        return f"{x:,.4g}" if abs(x) < 1000 else f"{x:,.0f}"
    return str(x)


# ---- Generator (sections 3.1 to 3.7) -------------------------------------------------------

P_out = 1000.0          # W
eff = 0.8
poles = 4
V_max = 48.0            # V
f = 50.0                # Hz, used to pick the speed
N = 120 * f / poles     # rpm
D, L = 0.070, 0.080     # m, the available core
B_av = 0.5              # Wb/m2
ac = 30000.0            # A conductors per metre (specific electric loading)
a = 2                   # parallel paths (wave winding)

check("Generator", "Speed N = 120 f / P", 1500, N, "rpm")
check("Generator", "Input power = 1 kW / 0.8", 1.25, P_out / eff / 1000, "kW")
check("Generator", "Current at 48 V = 1.25 kW / 48 V", 26.04, P_out / eff / V_max, "A")
P_core = PI**2 * D**2 * L * B_av * ac * N / 60
check("Generator", "Output equation P = pi^2 D^2 L Bav ac N/60", 1450, P_core, "W", "the core can carry 1 kW")
v = PI * D * N / 60
check("Generator", "Peripheral speed v = pi D N / 60", 5.50, v, "m/s")
e = B_av * L * v
check("Generator", "EMF per conductor e = B L v", 0.219, e, "V")
check("Generator", "Conductors in series = 48 V / e", 219, V_max / e, "")
Z = 438
check("Generator", "Total conductors (2 circuits)", 438, 2 * round(V_max / e), "")
pole_pitch = PI * D / poles
check("Generator", "Pole pitch = pi D / P", 0.0549, pole_pitch, "m")
phi = pole_pitch * L * B_av
check("Generator", "Flux per pole = pitch x L x Bav", 2.19, phi * 1e3, "mWb")
E = phi * Z * N / 60 * poles / a
check("Generator", "EMF check E = phi Z N/60 x P/a (Z = 438)", 48, E, "V")
slots = 19
check("Generator", "Slots = 438 / 24, rounded up to odd", 19, slots, "", "wave winding needs an odd number")
C = slots * 3
check("Generator", "Commutator segments = 19 x 3", 57, C, "")
yc = ((C - 1) / (poles / 2), (C + 1) / (poles / 2))
check("Generator", "Wave winding commutator pitch (C +/- 1)/(P/2)", 23, f"{yc[0]:.0f} or {yc[1]:.0f}", "",
      "23 doesn't satisfy the simplex wave-winding rule")
check("Generator", "Coil span (slots / P = 4.75 -> 5 slots)", "1-6", "1-6", "",
      "the span is right; the report's route via 23/4 isn't")
I_full = P_out / V_max
I_cond = I_full / a
A_cond = I_cond / 5.0
d = math.sqrt(4 * A_cond / PI)
check("Generator", "Current per conductor = (1000/48) / 2", 10.41, I_cond, "A")
check("Generator", "Conductor area at 5 A/mm2", 2.08, A_cond, "mm2")
check("Generator", "Conductor diameter d = sqrt(4A/pi)", 1.6, d, "mm")
check("Generator", "Wire gauge for that diameter", "SWG 28", f"SWG {nearest_swg(d)}", "",
      f"SWG 28 is {SWG[28]} mm; {d:.2f} mm is SWG {nearest_swg(d)}")
check("Generator", "Copper area in a slot (24 conductors)", 38, 24 * A_cond, "mm2",
      "the report multiplied 24 by the diameter (1.6 mm), not the area")
check("Generator", "Slot area with the report's 0.9 space factor", 42, 24 * A_cond / 0.9, "mm2",
      "0.9 is optimistic for round wire")
phi_p = 1.2 * phi
check("Generator", "Flux in pole = 1.2 x phi", 2.628, phi_p * 1e3, "mWb")
check("Generator", "Pole area at 1.5 Wb/m2", 1.752e-3, phi_p / 1.5, "m2")
check("Generator", "Pole width for 70 mm length", 25, phi_p / 1.5 / 0.070 * 1e3, "mm")
check("Generator", "Yoke area at 1.2 Wb/m2", 1095, phi_p / 2 / 1.2 * 1e6, "mm2")

# ---- Prime mover, the pulse motor (section 3.8) ---------------------------------------------

check("Motor", "1 hp", 745, 745.7, "W")
check("Motor", "Motor power used in the design", 400, 745.7, "W",
      "the report uses 1 hp / 2 ~ 400 W; 1 hp is 746 W")
f_m = 75.0
N_m = 120 * f_m / poles
check("Motor", "Speed N = 120 f / P (f = 75 Hz)", 2250, N_m, "rpm")
v_m = PI * D * N_m / 60
check("Motor", "Peripheral speed", 8.24, v_m, "m/s")
e_m = B_av * L * v_m
check("Motor", "EMF per conductor", 0.329, e_m, "V")
check("Motor", "Conductors = 500 V / e (one circuit)", 1519, 500 / e_m, "")
Z_m = 500 / (phi * N_m / 60 * poles / 1)
check("Motor", "Conductors from E = phi Z N/60 x P/a (a = 1)", 1013, Z_m, "",
      "the report used phi = 3.29 mWb here, not the 2.19 mWb it calculated")
A_m = 0.8 / 3.0
d_m = math.sqrt(4 * A_m / PI)
check("Motor", "Conductor area (0.8 A at 3 A/mm2)", 0.267, A_m, "mm2")
check("Motor", "Conductor diameter d = sqrt(4A/pi)", 0.45, d_m, "mm",
      "the report used sqrt(pi A / 4)")
check("Motor", "Wire gauge for that diameter", "SWG 36", f"SWG {nearest_swg(d_m)}", "",
      f"SWG 36 is {SWG[36]} mm; even 0.45 mm would be SWG {nearest_swg(0.45)}")

# ---- Capacitor bank (section 3.11) -----------------------------------------------------------

C_bank = 3 * (100e-6 / 2)   # 3 parallel banks of 2 x 100 uF in series
check("Capacitors", "Capacitance of 3 banks (2 x 100 uF in series each)", 150, C_bank * 1e6, "uF")
check("Capacitors", "Energy at 800 V (the capacitors' rating)", 48, 0.5 * C_bank * 800**2, "J")
check("Capacitors", "Energy at 500 V (what the booster supplies)", 48, 0.5 * C_bank * 500**2, "J",
      "the bank only charges to the booster's 500 V")

# ---- Tests (chapter 4) -------------------------------------------------------------------------

with open(HERE / "data" / "battery_charging_test.csv") as fh:
    charge = [(float(r["time_min"]), float(r["charging_current_a"])) for r in csv.DictReader(fh)]


def amp_hours(upto_min):
    total = 0.0
    for (t0, i0), (t1, i1) in zip(charge, charge[1:]):
        if t1 <= upto_min:
            total += (i0 + i1) / 2 * (t1 - t0) / 60
    return total


check("Tests", "Charge into the 60 Ah battery after 60 min", "fully charged", f"{amp_hours(60):.2f} Ah",
      "", f"{amp_hours(60) / 60 * 100:.0f}% of 60 Ah; the falling current shows the voltage rising, not a full battery")
check("Tests", "Charge after 100 min", "-", f"{amp_hours(100):.2f} Ah", "", f"{amp_hours(100) / 60 * 100:.0f}% of 60 Ah")
check("Tests", "Highest power shown in the tests", "1 kVA (design)", f"about {charge[0][1] * 12.5:.0f} W",
      "", "6.46 A into a battery at about 12.5 V; 1 kVA was never measured")
with open(HERE / "data" / "no_load_test.csv") as fh:
    no_load = {float(r["speed_rpm"]): float(r["output_voltage_v"]) for r in csv.DictReader(fh)}
check("Tests", "No-load voltage at 1500 rpm (design 48 V)", 49.4, no_load[1500], "V",
      f"within {abs(no_load[1500] - 48) / 48 * 100:.0f}% of the design")

with open(HERE / "data" / "bill_of_materials.csv") as fh:
    bom = list(csv.DictReader(fh))
total = sum(int(r["total_naira"]) for r in bom)
check("Cost", "Bill of materials total (sum of the rows)", 124500, total, "naira", tol=0.0)
for r in bom:
    if r["quantity"] and int(r["quantity"]) * int(r["unit_price_naira"]) != int(r["total_naira"]):
        check("Cost", f"{r['item']}: {r['quantity']} x {r['unit_price_naira']}", int(r["total_naira"]),
              int(r["quantity"]) * int(r["unit_price_naira"]), "naira", tol=0.0)

# ---- Print ---------------------------------------------------------------------------------------

width = max(len(q) for _, q, *_ in rows)
section = None
for sec, quantity, report, ours, unit, status, note in rows:
    if sec != section:
        print(f"\n== {sec}")
        section = sec
    flag = "!!" if status == "DIFFERS" else "  "
    line = f"{flag} {quantity:<{width}}  report: {fmt(report):>14}  re-computed: {fmt(ours):>18} {unit}"
    print(line + (f"   ({note})" if note else ""))
print(f"\n{sum(1 for r in rows if r[5] == 'ok')} agree, {sum(1 for r in rows if r[5] == 'DIFFERS')} differ (marked !!).")
