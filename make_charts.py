"""Plot the report's test results (chapter 4) into charts/, in plain Matplotlib style.

Reads the CSV files in data/, which hold the report's Table 4.1 and Table 4.7 unchanged.
Run it from the repository folder:

    python make_charts.py
"""

import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
OUT = HERE / "charts"


def read(name, x, y):
    with open(HERE / "data" / name) as fh:
        rows = list(csv.DictReader(fh))
    return [float(r[x]) for r in rows], [float(r[y]) for r in rows]


def save(name):
    OUT.mkdir(exist_ok=True)
    plt.savefig(OUT / name, dpi=150, bbox_inches="tight")
    plt.close()


# ---- Table 4.1: generator output voltage against speed, no load --------------------------------

speed, volts = read("no_load_test.csv", "speed_rpm", "output_voltage_v")
plt.figure(figsize=(10, 6))
plt.plot(speed, volts, label="Measured output voltage (V)", marker="o")
plt.plot([1500], [48], "rx", markersize=12, markeredgewidth=2, label="Design: 48 V at 1500 rpm")
plt.title("Generator Output Voltage against Speed (No Load)")
plt.xlabel("Speed (rpm)")
plt.ylabel("Output voltage (V)")
plt.grid(True)
plt.legend()
save("no_load_voltage.png")

# ---- Table 4.7: charging current into a 12 V 60 Ah battery --------------------------------------

t, amps = read("battery_charging_test.csv", "time_min", "charging_current_a")
plt.figure(figsize=(10, 6))
plt.plot(t, amps, label="Charging current (A)", marker="o", color="orange")
plt.title("Battery Charging Current against Time (24 V output, 1300-1550 rpm)")
plt.xlabel("Charging time (minutes)")
plt.ylabel("Charging current (A)")
plt.grid(True)
plt.legend()
save("charging_current.png")

# ---- The same test as charge delivered (trapezoid rule) ---------------------------------------

ah = [0.0]
for k in range(1, len(t)):
    ah.append(ah[-1] + (amps[k - 1] + amps[k]) / 2 * (t[k] - t[k - 1]) / 60)
k60 = t.index(60)
plt.figure(figsize=(10, 6))
plt.plot(t, ah, label="Charge delivered (Ah)", marker="o", color="green")
plt.annotate(f"{ah[k60]:.1f} Ah after 60 min\n= {ah[k60] / 60 * 100:.0f}% of the 60 Ah battery",
             (60, ah[k60]), xytext=(25, ah[-1] * 0.85), arrowprops={"arrowstyle": "->"})
plt.title("Charge Delivered to the 12 V, 60 Ah Battery")
plt.xlabel("Charging time (minutes)")
plt.ylabel("Charge delivered (Ah)")
plt.grid(True)
plt.legend(loc="lower right")
save("charge_delivered.png")

print(f"No-load voltage at 1500 rpm: {volts[speed.index(1500)]} V (design 48 V)")
print(f"Charge delivered: {ah[k60]:.2f} Ah after 60 min, {ah[-1]:.2f} Ah after {t[-1]:.0f} min")
print(f"Charts written to {OUT}")
