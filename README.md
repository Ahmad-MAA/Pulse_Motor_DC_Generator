# ⚡ Pulse-Driven DC Motor–Generator Set (1 kVA design)

An undergraduate engineering project (2017, Nigeria): the **design, construction and testing** of a 4-pole DC generator
driven by a DC motor that is run in pulses. The power comes from a 12 V battery through a 500 V DC booster and a
capacitor bank. The generator gives 12 V, 24 V and 48 V outputs, and can feed back to the battery through a blocking
diode.

> 📘 **New to electrical machines?** [EXPLAINED.md](EXPLAINED.md) explains the project in plain language: the idea,
> every term, the results, and answers to the questions people usually ask.
>
> 📄 The original report is kept unchanged in [`report/JUNE_PROJECT.docx`](report/JUNE_PROJECT.docx). This README
> summarises it, re-checks its calculations and test data, and lists the corrections (see
> [Corrections](#-corrections-to-the-original-report)).

---

## ♻️ About "self-sustaining"

The report's title is *"Design and Construction of a 1kVA Self-Sustainable DC Generator"*. Its aim was a system that
keeps running by recharging its own battery. That aim **can't be met by any motor–generator loop**, and the honest
results below are more useful than the claim.

- A motor turns electrical energy into motion, and a generator turns motion back into electrical energy. Each step loses
  some energy as heat, friction and noise. At the report's own 80% efficiency for each machine, only about
  **64%** of the energy taken from the battery could ever come back.
- So the battery must run down. This follows from the conservation of energy, not from a fault you can tune out.
- The report's own test fits this: the system **ran for about 30 minutes on no load**, powered by the energy stored in
  its 12 V, 50 Ah battery (about 600 Wh), and the report calls the work *"still work in progress"*.

What the project *does* show is real engineering: a generator and a motor designed from first principles, built by hand
(cores re-insulated, coils wound on bobbins), and tested.

---

## 🔧 How the system works

```mermaid
flowchart LR
    B["12 V battery<br/>(50 Ah)"] --> DB["DC booster<br/>12 V → 500 V"]
    DB --> CB["Capacitor bank<br/>energy store"]
    CB --> CS["Commutator switch<br/>3 contacts, 120° apart"]
    CS --> M["Pulse motor<br/>(prime mover)"]
    M -- "shaft" --> G["4-pole DC generator"]
    G --> O["Outputs<br/>12 / 24 / 48 V"]
    G -- "blocking diode" --> B
```

1. A **start switch** turns on the **DC booster**, which steps the battery's 12 V up to **500 V** and charges the
   **capacitor bank**.
2. The motor shaft is given a push. Mechanical **commutator switch** contacts on the shaft then release short bursts of
   the capacitors' energy into the motor at the right points in each turn (the **pulse drive**).
3. As the motor speeds up, it needs fewer pulses to keep turning. The aim was about **1500 rpm**.
4. The motor turns the **DC generator**, which gives the outputs. A **blocking diode** lets the generator charge the
   battery but stops the battery discharging back into the generator.

![Complete circuit diagram](figures/complete_circuit.jpg)

*Complete circuit, from the report (Figure 3.4).*

---

## 📐 Design

The design follows the standard DC-machine output equation and winding rules (the report cites Theraja, 2005). Every value below was re-computed by [`design_calcs.py`](design_calcs.py). Values marked ✏️
are corrected from the report, as explained in [Corrections](#-corrections-to-the-original-report).

### Generator

| Quantity | Value |
|---|---|
| Rated output | 1 kW at 80% efficiency (1.25 kW input) |
| Poles, speed | 4 poles, **1500 rpm** (from f = PN/120 at 50 Hz) |
| Outputs | 12 V, 24 V, 48 V; about 21 A at 48 V (1 kW / 48 V) |
| Core (an existing unit, rewound) | diameter D = 70 mm, length L = 80 mm |
| Flux density, electric loading | B<sub>av</sub> = 0.5 Wb/m², ac = 30,000 A/m (natural cooling) |
| Output the core can carry | P = π²D²L·B<sub>av</sub>·ac·N/60 = **1.45 kW**, so 1 kW fits |
| Flux per pole | 2.19 mWb |
| Armature conductors | **438**, which gives E = ΦZN/60 × P/a = **48 V** at 1500 rpm |
| Winding | wave winding, 19 slots, 24 conductors per slot, 57 commutator segments, coil span 1–6 |
| Commutator pitch | ✏️ 28 or 29 (the report says 23) |
| Conductor | 2.08 mm² (5 A/mm²), diameter 1.6 mm, ✏️ **SWG 16** |
| Pole | 70 mm long, 25 mm wide (1.5 Wb/m²) |
| Yoke | about 1,100 mm² cross-section (1.2 Wb/m²) |

![Generator circuit](figures/generator_circuit.jpg)

*Generator circuit: armature, shunt field and load (Figure 3.2).*

### Prime mover (pulse motor)

| Quantity | Value |
|---|---|
| Supply | 500 V DC, from the booster and capacitor bank |
| Speed | 2250 rpm design (f = 75 Hz, 4 poles) |
| Power | the report uses about 400 W ("1 hp / 2"); ✏️ 1 hp is 746 W |
| Current | about 0.8–1 A at 500 V, which is the point of the high voltage: low current for the same power |
| Armature conductors | about **1,519** in one circuit (✏️ the report's second check gives 1,013) |
| Conductor | 0.267 mm² (3 A/mm²), ✏️ diameter **0.58 mm**, about **SWG 24** |

![Motor circuit](figures/motor_circuit.jpg)

*Motor circuit with the mechanical commutator switch (from the report).*

### Booster and capacitor bank

- **DC booster:** a commercial 12 V → 500 V converter (not designed in this work). It was measured switching at
  **22 kHz**.
- **Capacitor bank:** 400 V, 100 µF capacitors in pairs in series (800 V rating, 50 µF per pair), with three pairs in
  parallel = 150 µF. Charged to the booster's 500 V, that stores ✏️ **18.75 J**. The report's 48 J assumes 800 V. The
  final build used more banks.

![DC booster circuit](figures/booster_circuit.jpg)

*Boost converter (Figure 3.9A).*

---

## 🔨 Construction

- The **generator core** was an available unit. The old windings were removed, and the core was cleaned and
  re-insulated with masking tape and varnish.
- **Bobbins** (coil formers) were made from Bakelite around a wooden plug. The coils were wound on a winding machine,
  and the plug was knocked out afterwards.
- **Insulation:** 0.3 mm pressboard between windings, and varnish for binding and insulation, which matters at 500 V.
- The **pulse motor** was rewound in the same way, for 500 V operation.

---

## 📈 Test results

### No-load voltage against speed

![Generator output voltage against speed](charts/no_load_voltage.png)

| Speed (rpm) | 100 | 300 | 400 | 600 | 800 | 1000 | 1200 | 1300 | 1400 | 1500 |
|---|---|---|---|---|---|---|---|---|---|---|
| Output voltage (V) | 0.1 | 5.4 | 10.3 | 20.7 | 25.8 | 33.1 | 39.8 | 44.9 | 46.7 | 49.4 |

- The voltage rises almost in proportion to speed, as a DC generator's should (E ∝ N).
- At **1500 rpm it gave 49.4 V**, within 3% of the **48 V design**. The design calculations and the build agree.

### Other tests

- **Continuity:** the windings and core were checked with a multimeter for shorts and continuity. The report gives no
  readings.
- **Pulse motor:** it reached **1900 rpm**, once the commutator switch contacts were aligned close to the motor's
  poles.
- **DC booster:** it built up from 12 V to 500 V, switching at 22 kHz.

### Charging a battery

The generator's 24 V output (at 1300–1550 rpm) charged a discharged 12 V, 60 Ah battery (APC V2360A, starting at
10.2 V). It also lit some DC bulbs.

![Charging current against time](charts/charging_current.png)
![Charge delivered](charts/charge_delivered.png)

- The current fell from **6.46 A to 1.95 A** over 100 minutes.
- Adding it up, the battery received **3.2 Ah in the first hour** and **4.6 Ah in 100 minutes**: about **5% and 8%**
  of its 60 Ah capacity.
- So the battery was **not** fully charged after an hour, as the report says. The current falls because the battery's
  voltage rises as it takes charge.
- The highest power the tests show is about **80 W** (6.46 A into a battery at about 12.5 V). The **1 kVA** rating is
  the design value; it was not measured.

---

## ✏️ Corrections to the original report

[`design_calcs.py`](design_calcs.py) prints these next to the report's values. 30 values agree and 13 differ:

| Item | Report | Corrected | Why |
|---|---|---|---|
| "Self-sustaining" | the aim and title | not possible | a motor–generator loop always loses energy; the 30-minute run used the battery's stored energy |
| Battery after 1 hour of charging | "fully charged" | 3.2 Ah, about 5% of 60 Ah | the charge in Table 4.7 adds up to 3.2 Ah |
| Power demonstrated | 1 kVA | about 80 W | the highest measured charging current was 6.46 A |
| Generator wire gauge | SWG 28 | **SWG 16** | SWG 28 is 0.376 mm; the calculated 1.6 mm is SWG 16 |
| Motor wire diameter | 0.45 mm | **0.58 mm** | the report used √(πA/4) instead of √(4A/π) |
| Motor wire gauge | SWG 36 | **SWG 24** | SWG 36 is 0.193 mm |
| Wave winding commutator pitch | 23 | **28 or 29** | for 57 segments and 4 poles, (C ± 1)/(P/2) |
| Copper area in a slot | 38 mm² | **50 mm²** | 24 × the conductor *area* (2.08 mm²), not × the diameter |
| Motor conductors (EMF check) | 1,013 | **about 1,516** | the report used 3.29 mWb instead of the calculated 2.19 mWb; the other method gives 1,519 |
| Motor power | "1 hp = 745 W / 2 ≈ 400 W" | 1 hp = 746 W | unclear whether the motor is 1 hp or ½ hp |
| Capacitor energy | 48 J | **18.75 J** | the bank charges to 500 V, not to its 800 V rating |
| Bill of materials total | ₦124,500 | **₦124,200** | the sum of the rows; masking tape 4 × ₦400 is ₦1,600, not ₦1,200 |
| Battery size | "12 V 60 mAh" (ch. 1) | 12 V, 50 Ah | chapter 3 gives 50 Ah |

The "0.9 space factor" for the slot is also optimistic for round wire, so the slots probably needed more room than the
42 mm² calculated.

---

## 💰 Bill of materials (January 2017)

21 items, in [`data/bill_of_materials.csv`](data/bill_of_materials.csv). The largest costs were the copper conductors
(₦50,000), miscellaneous items (₦20,000), the generator core (₦10,000) and the motor (₦10,000). The rows add up to
**₦124,200**; the report's total is ₦124,500.

---

## ⚠️ Limitations and next steps

- **Measure the energy balance.** Record the battery's voltage and current going *into* the motor alongside the
  generator's output. That shows the system's real efficiency, which must be below 100%.
- **Load-test the generator properly:** voltage and current at increasing loads, up to its 1 kW rating.
- **Measure charging by charge, not by current.** Track the battery voltage and the amp-hours delivered.
- The report's own recommendations: more winding turns, a higher drive voltage and a bigger capacitor bank, to cut the
  battery drain and improve speed control. These can improve efficiency, but can't make the loop self-sustaining.
- **A practical stand-alone system** would charge the battery from an outside energy source (solar, wind, small hydro)
  and use this kind of generator only as a backup.

---

## 📁 Repository structure

```
Pulse_Motor_DC_Generator/
├── README.md
├── EXPLAINED.md              # the project in plain language
├── report/
│   └── JUNE_PROJECT.docx     # the original report, unchanged
├── data/                     # the report's tables as CSV
│   ├── no_load_test.csv          # Table 4.1
│   ├── battery_charging_test.csv # Table 4.7
│   └── bill_of_materials.csv     # Table 4.8
├── figures/                  # circuit diagrams from the report
├── charts/                   # plots of the test data
├── design_calcs.py           # re-computes the design and checks the data
├── make_charts.py            # draws charts/ from data/
└── requirements.txt
```

## ⚙️ How to run

You need Python 3.8 or newer. `design_calcs.py` uses only the standard library; `make_charts.py` needs Matplotlib.

```bash
git clone https://github.com/Ahmad-MAA/Pulse_Motor_DC_Generator.git
cd Pulse_Motor_DC_Generator
pip install -r requirements.txt
python design_calcs.py      # the report's values next to re-computed ones; !! marks a difference
python make_charts.py       # redraws the charts in charts/
```

---

### ✉️ Author

**Ahmad Abubakar Musa** · 🐙 [github.com/Ahmad-MAA](https://github.com/Ahmad-MAA)
