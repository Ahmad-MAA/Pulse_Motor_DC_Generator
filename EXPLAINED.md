# This project, explained simply

A plain-language guide to **Pulse_Motor_DC_Generator**: what was built, the ideas behind it, the problem it tackled,
what the tests found, and how to answer questions about it. No background in electrical engineering is needed. The
technical version is in the [README](README.md).

---

## 1. The 5-year-old version

You have a toy car with a battery. You tie a little dynamo (like the light on a bicycle) to its wheels, and you connect
the dynamo back to the battery. Will the car drive forever?

**No.** Every time energy changes form, a bit of it escapes as heat, noise and rubbing. Some of the battery's energy
becomes motion; some of that motion becomes electricity again; but each time, a little is lost. So less comes back than
went out, and the car slowly runs down.

This project built a grown-up version of that toy:

- a **battery** and a **motor** (the part that spins);
- a **generator** (the part that makes electricity when it's spun);
- a clever way of pushing the motor in short **pulses**, so it uses less.

It made real electricity, lit bulbs and charged a battery. It couldn't keep itself going forever, because nothing can.
But it showed how to design, build and test electrical machines by hand.

---

## 2. Words you need, explained

| Word | What it means in everyday language |
|---|---|
| **DC (direct current)** | Electricity that flows one way, like from a battery. |
| **AC (alternating current)** | Electricity that switches direction many times a second, like from a wall socket. |
| **Generator** | A machine that makes electricity when you spin it. Magnets and coils of wire do the work. |
| **Motor** | The opposite: electricity goes in, spinning comes out. |
| **Prime mover** | Whatever spins the generator: here, the motor. In a normal generator it's a petrol or diesel engine. |
| **Armature** | The spinning part of the machine, with coils of wire in slots. |
| **Field winding / poles** | The coils that make the magnetic field. This machine has **4 poles** (magnetic north-south pairs). |
| **Commutator and brushes** | A ring of copper segments and sliding contacts. They let the generator give DC instead of AC. |
| **EMF (voltage made)** | The "push" the generator creates. It grows with speed: spin twice as fast, get about twice the voltage. |
| **rpm** | Revolutions per minute: how fast the shaft spins. |
| **Magnetic flux (Wb, webers)** | The amount of magnetism passing through the machine. **Flux density** (Wb/m², or tesla) is how concentrated it is. |
| **Conductors / turns** | Lengths of wire in the armature. More of them means more voltage. |
| **Wave winding** | One standard way of connecting the armature coils to the commutator. |
| **Current density (A/mm²)** | How much current each square millimetre of wire carries. Too much, and the wire overheats. |
| **SWG (Standard Wire Gauge)** | A British numbering for wire thickness. Bigger numbers mean **thinner** wire: SWG 16 is 1.6 mm, SWG 36 is 0.19 mm. |
| **Laminations** | Thin steel sheets stacked to make the core. Thin layers cut wasted currents (eddy currents) in the steel. |
| **Bobbin** | The former the coil is wound on. |
| **Varnish** | A coating that glues and insulates the windings. It matters a lot at 500 V. |
| **DC booster (DC–DC converter)** | A circuit that turns low voltage into high voltage, here 12 V into 500 V. |
| **Capacitor / capacitor bank** | A component that stores electrical energy and can release it very quickly. A bank is several together. |
| **Joule (J)** | A unit of energy. Lifting a 1 kg bag of sugar 10 cm uses about 1 J. |
| **Ah (amp-hours)** | How much charge a battery holds. A 60 Ah battery can give 1 A for 60 hours, or 6 A for 10 hours. |
| **Wh (watt-hours)** | How much energy. Volts × Ah: a 12 V, 50 Ah battery holds about **600 Wh**. |
| **kW and kVA** | Power: how fast energy is used or made. For DC they are the same: **1 kVA = 1,000 W**. |
| **Efficiency** | How much of the energy going in comes out as useful energy. 80% means 20% is lost, mostly as heat. |
| **Blocking diode** | A one-way valve for electricity. It lets the generator charge the battery, but stops the battery draining back. |
| **Self-excitation / residual magnetism** | A generator can make its own field: a little leftover magnetism starts it, and the output strengthens it. |
| **Conservation of energy** | Energy can't be created or destroyed, only changed from one form to another. |
| **Perpetual motion** | A machine that runs forever with no outside energy. Conservation of energy, and the losses in every real machine, make it impossible. |

---

## 3. The problem the project tackled

**The setting:** in Nigeria, mains electricity has been unreliable for a long time. Many homes and businesses rely on
batteries, but the batteries need charging, and that's a problem when there is no power to charge them.

**The question:** can you build a DC generator, with no petrol or diesel engine, that charges batteries and powers DC
equipment? Examples are telecom masts (which run on 48 V DC), street lights and battery banks.

**The idea:** replace the engine with an electric motor, and drive that motor very efficiently:

- use **high voltage (500 V)**, so the motor draws a small current;
- store energy in **capacitors** and release it in **pulses**;
- let the spinning shaft's **momentum** carry it between pulses.

The hope was that the generator could recharge the motor's battery and keep the whole system running. Section 6
explains why it can't.

---

## 4. How it works, step by step

1. **Start:** the 12 V battery powers a **booster**, which raises it to **500 V** and fills the **capacitor bank**.
2. **Push:** the shaft is given a nudge. Switch contacts on the shaft close at just the right moments in each turn, and
   release a burst of the capacitors' energy into the motor.
3. **Momentum:** as the motor speeds up, it needs fewer bursts to keep going. The target was about **1500 rpm**.
4. **Make electricity:** the motor spins the **generator**, which gives **12 V, 24 V or 48 V**.
5. **Feed back:** a **blocking diode** lets the generator's output charge the battery.

**Why 500 V?** Power is volts × amps. To get 500 W at 12 V, you'd need about 42 A, a huge current that heats the wires
and strains the battery. At 500 V, the same 500 W needs only 1 A. It's like moving water: a thin pipe at high pressure
can deliver as much as a fat pipe at low pressure. But the energy still has to come from the battery.

---

## 5. Designing the machines, in plain words

The design is a chain of standard engineering formulas. Each step decides one thing:

1. **How big must the generator be?** The output equation links power to the core's size, magnetism and speed. The
   available core (70 mm across, 80 mm long) could carry about **1.45 kW** at 1500 rpm, so it was big enough for 1 kW.
2. **How much wire?** Each conductor moving through the magnetic field makes about 0.22 V. To reach 48 V, the armature
   needs **438 conductors**, arranged in a wave winding.
3. **How thick is the wire?** At 1 kW and 48 V, the current is about 21 A, shared between 2 paths. Keeping each square
   millimetre at 5 A, the wire is **1.6 mm** thick (SWG 16).
4. **How big are the poles and yoke** (the steel that carries the magnetism)? They're sized so the steel isn't
   overloaded with flux.
5. **The motor** was designed the same way, but for 500 V and about 1 A, so with many turns of thin wire (about 1,500
   conductors of 0.58 mm wire).

**The test that proves the design:** the generator was designed to give **48 V at 1500 rpm**. When built and spun at
1500 rpm, it gave **49.4 V**, within 3%. The maths on paper matched the machine on the bench.

---

## 6. The big question: can it run itself?

**No, and that's physics, not a mistake in the build.**

Imagine 100 units of energy leave the battery:

| Step | Energy left | Lost as heat, friction and noise |
|---|---|---|
| Battery → motor → spinning shaft (80% efficient) | 80 | 20 |
| Spinning shaft → generator → electricity (80% efficient) | **64** | 16 |
| Back into the battery | 64 at most | (charging loses a little more) |

So at best 64 units come back for every 100 that go out, and the battery runs down. The booster, switches and bearings
lose more on top. Pulsing the motor and using a high voltage can **reduce** the losses, but they can't make them zero,
let alone negative. Getting more out than you put in would break the conservation of energy.

**What the test showed:** the system ran by itself for **about 30 minutes on no load**. That energy came from the
battery: a 12 V, 50 Ah battery holds about 600 Wh. The report itself calls the work "still work in progress".

---

## 7. What the tests found

| Test | Result | In everyday terms |
|---|---|---|
| No-load voltage at 1500 rpm | **49.4 V** (design 48 V) | the design works |
| Voltage against speed | rises almost in proportion | exactly how a DC generator should behave |
| Pulse motor top speed | **1900 rpm** | the pulse drive can spin it fast |
| Booster | 12 V → 500 V, switching 22,000 times a second | |
| Charging a 60 Ah battery, first hour | **3.2 Ah** delivered (about 5%) | roughly one 10,000 mAh phone power bank's worth of energy |
| Highest power shown | about **80 W** | less than one old 100 W light bulb |
| Self-running | about **30 minutes**, no load | running on the battery's stored energy |

![Voltage against speed](charts/no_load_voltage.png)

![Charge delivered](charts/charge_delivered.png)

**Two things the original report got wrong, and this repo corrects:**

- It said the battery was **fully charged after an hour**. The data shows only about 5% of the battery's capacity went
  in. The current dropped because the battery's voltage rose, not because the battery was full.
- It called the machine **1 kVA**. That is the design rating; the tests never measured more than about 80 W.

---

## 8. Where this kind of machine is useful

- **Battery charging and DC power:** telecom masts (48 V DC), LED lighting, battery banks. The generator itself is a
  sound design; it just needs an outside source to spin it.
- **Backup power:** the same generator, spun by an engine, a water wheel or a wind turbine.
- **Motor–generator sets:** in industry, a motor driving a generator is used to change voltage or isolate circuits. That
  is a real, useful job, as long as nobody expects free energy.
- **Teaching:** designing and winding a machine by hand teaches how magnetism, wire and steel trade off.

---

## 9. Defending the project: likely questions, and good answers

**"In one sentence, what did you build?"**
> I designed, built and tested a 4-pole DC generator rated at 1 kW, driven by a 500 V pulse-driven DC motor fed from a
> 12 V battery through a booster and capacitor bank. It gave 49.4 V at 1500 rpm against a 48 V design, lit DC bulbs and
> charged a battery.

**"Isn't 'self-sustaining' just perpetual motion?"**
> Yes, and that's the honest answer. The original aim was a system that recharges its own battery, but every motor and
> generator loses energy. At 80% each, at most about 64% comes back, so the battery always runs down. The 30-minute
> self-run used the battery's stored energy. What the project does show is the design, build and testing of the
> machines, and that the generator performs as designed.

**"Then why pulse the motor and use 500 V?"**
> High voltage means a small current for the same power, which cuts the heat lost in the wires. Pulsing lets the
> shaft's momentum carry it between pushes. Both improve efficiency. Neither can push efficiency above 100%.

**"How do you know your design calculations were right?"**
> The generator was designed for 48 V at 1500 rpm, and the built machine gave 49.4 V at 1500 rpm, within 3%. And the
> voltage rose almost in proportion to speed, as theory says it should.

**"Is it really 1 kVA?"**
> 1 kVA is the design rating, and the core can carry about 1.45 kW on paper. The tests never loaded it to that level:
> the most power measured was about 80 W, charging a battery. A full load test is the next step.

**"Did the battery really charge fully in an hour?"**
> No. My report said so, but adding up the charging currents shows about 3.2 Ah went into a 60 Ah battery in that hour,
> about 5%. The current fell because the battery's voltage rose. I've corrected this in the repo.

**"Did you find any other mistakes in your report?"**
> Yes, and the repo lists them. For example: the generator wire is 1.6 mm, which is SWG 16, not SWG 28; the motor wire
> diameter used the wrong formula (it should be 0.58 mm, not 0.45 mm); the capacitor energy assumed 800 V when the
> booster gives 500 V (18.75 J, not 48 J); and the bill of materials adds up to ₦124,200, not ₦124,500. A script,
> `design_calcs.py`, re-computes every value: 30 agree and 13 differ.

**"Why a DC generator, when most things use AC?"**
> Batteries, telecom equipment (48 V DC), LED lights and solar systems all use DC. A DC generator can charge them
> directly, without an inverter or rectifier.

**"What would you do differently?"**
> 1. Measure the energy going into the motor as well as coming out of the generator, to show the real efficiency.
> 2. Load-test the generator up to its rating.
> 3. Track battery charge in amp-hours and voltage, not just current.
> 4. Drive the generator from an outside source such as solar, wind or water, and use the pulse motor work to study
>    drive efficiency.

**"Did you have any help?"**
> Answer this honestly, in your own words. For example: the design, construction and tests were my undergraduate work
> in 2017. In 2026, I used an AI coding assistant (Claude Code) to re-check the calculations against the report, plot
> the test data and write these explanations. I reviewed and merged each change myself.

---

## 10. The whole project in one paragraph

This undergraduate project designed, built and tested a 4-pole DC generator (1 kW design), driven by a DC motor that is
pushed in pulses from a 500 V capacitor bank, charged from a 12 V battery through a booster. The generator was sized
from first principles and wound by hand. It gave **49.4 V at 1500 rpm against a 48 V design**, lit DC bulbs and charged
a battery. The original goal, a system that keeps itself running by recharging its own battery, is impossible: every
motor and generator loses energy, so at best about two-thirds comes back. The 30-minute self-run came from the battery's
stored energy. Re-checking the report also showed that the battery received about 5% of its charge in the first hour,
not a full charge, and that the highest measured power was about 80 W. Those corrections are in the README. The
generator design is sound. To be a real power source, it needs an outside source to spin it.
