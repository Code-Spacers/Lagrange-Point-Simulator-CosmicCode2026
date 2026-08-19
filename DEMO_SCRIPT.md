# 🎥 2–3 Minute Loom Demo Script

Use this as a read-aloud script. Keep the browser and the Streamlit app visible while recording.

## 0:00–0:20 — Introduction

> Hi, this is our Lagrange Point Simulator for Cosmic Code 2026.
>
> The project demonstrates the five Lagrange points in the circular restricted three-body problem. We model two massive bodies orbiting their common barycenter and a third, massless satellite near a Lagrange point.

## 0:20–0:45 — Show the parameters

Point to the sidebar.

> The simulator allows us to change the masses of the two primary bodies and their separation distance.
>
> The default values are Earth–Moon-like: about 5.972 times 10 to the 24 kilograms for the first body, 7.342 times 10 to the 22 kilograms for the second body, and a separation of 384,400 kilometers.

Point to the main plot.

> The application automatically calculates L1 through L5 in normalized rotating-frame coordinates and also provides their physical coordinates.

## 0:45–1:15 — L4 stability demonstration

Select **L4**.

Use approximately:
- Simulation time: `20`
- Integration steps: `5000`
- Position perturbation: `0.001`
- Velocity perturbation: `0.001`

Click **Run satellite simulation**.

> Now I will test L4. The satellite is intentionally moved slightly away from the exact equilibrium point.
>
> After the simulation, we can see that the trajectory stays in the local neighborhood of L4. This demonstrates the stable behavior expected for L4 and L5 when the mass ratio is below the classical stability threshold.

Point to the maximum-distance result.

> For this run, the maximum distance is only about 0.010 normalized units.

## 1:15–1:45 — L1 instability demonstration

Select **L1** and keep the same settings.

Click **Run satellite simulation**.

> Now I will perform the same experiment at L1.
>
> L1 is a collinear equilibrium point and is locally unstable. After applying the same small perturbation, the satellite moves substantially away from the equilibrium region.

Point to the result.

> In this run, the maximum distance is about 0.270 normalized units, which is much larger than the L4 result.

## 1:45–2:10 — Explain the remaining points

Select or briefly show L2, L3 and L5 if time permits.

> The same experiment can be repeated for all five points.
>
> L1, L2 and L3 are classified as unstable in this ideal model, while L4 and L5 can be stable when the mass ratio satisfies the classical criterion.

## 2:10–2:35 — Assumptions / limitations

> The main assumptions are circular primary orbits, point masses, and a massless satellite. The trajectory is integrated numerically using fourth-order Runge–Kutta in normalized rotating-frame units.
>
> This is intended as an educational and visualization tool, not as a high-fidelity spacecraft mission-design simulator.

## 2:35–2:45 — Closing

> Overall, the simulator makes the Lagrange-point concept interactive and shows the difference between stable and unstable local behavior through an actual numerical trajectory experiment.

Stop recording.

---

## Important recording checklist

Before recording:

- Make sure the Streamlit app is running.
- Use the default Earth–Moon-like parameters.
- Set `L4`, run once and show the green/local-neighborhood result.
- Set `L1`, run once and show the warning/substantial-distance result.
- Keep the same perturbation and simulation settings for a fair comparison.
- Do not spend time explaining individual lines of code.
- Keep the recording between **2 and 3 minutes**.
- Upload the recording to **Loom** as required by the hackathon.
- Copy the Loom link into `README.md` before pushing to GitHub.
