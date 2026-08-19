## 🚀 Live Demo

[Launch the Lagrange Point Simulator](https://lagrange-point-simulator-cosmiccode2026-jps4jeezch4q5hl7c8gfhl.streamlit.app)


# 🛰️ Lagrange Point Simulator — Cosmic Code 2026

An interactive **Python + Streamlit** demonstration of the five Lagrange points (L1–L5) in the **circular restricted three-body problem (CR3BP)**.

The simulator lets the user change the two primary masses and their separation, calculates L1–L5 automatically, visualizes them in the rotating frame, and runs a perturbed test-satellite experiment to demonstrate local stability behavior.

## 🎯 Problem / Goal

Lagrange points are locations in a two-body system where a small third object can remain in a fixed position relative to the two primary bodies in the ideal rotating-frame model.

The goal of this project is to make that concept visual and interactive:

- Calculate **L1, L2, L3, L4 and L5**
- Display their normalized and physical coordinates
- Show the effect of changing the primary masses
- Perturb a satellite near a selected Lagrange point
- Visualize whether the satellite stays near the equilibrium or moves away
- Classify L4/L5 using the classical mass-ratio stability criterion

## 🧠 Scientific Approach

The project uses the **circular restricted three-body problem**:

1. Two primary bodies orbit their common barycenter on circular orbits.
2. The third body (the satellite) is treated as massless, so it does not affect the primaries.
3. The equations are expressed in a normalized co-rotating frame:
   - primary separation = 1
   - angular velocity = 1
   - gravitational constant is absorbed into the normalization
4. L1–L3 are found numerically from the collinear equilibrium equation using `scipy.optimize.brentq`.
5. L4 and L5 are calculated from their analytical triangular coordinates.
6. The satellite trajectory is integrated using a fourth-order Runge–Kutta (RK4) method.
7. A small position/velocity perturbation is applied so the simulation can reveal local behavior instead of remaining exactly at an equilibrium.

## 🌍 Default Demonstration

The default values are Earth–Moon-like:

- Primary 1 mass: `5.972 × 10²⁴ kg`
- Primary 2 mass: `7.342 × 10²² kg`
- Separation: `384,400 km`

For these values:

- Mass ratio μ ≈ **0.012145**
- L4/L5 satisfy the classical stability criterion
- L1, L2 and L3 are classified as unstable
- L4 and L5 are classified as stable for this mass ratio

With the demo settings shown in the project (`20` normalized time units, `5000` integration steps, position perturbation `0.001`, velocity perturbation `0.001`), a representative run gives approximately:

| Point | Maximum distance from selected point | Result |
|---|---:|---|
| L1 | 0.270131 | Moves substantially away |
| L2 | 5.803932 | Moves substantially away |
| L3 | 0.448867 | Moves substantially away |
| L4 | 0.010176 | Remains in local neighborhood |
| L5 | 0.013344 | Remains in local neighborhood |

These values depend on the selected simulation settings and are intended as a visual demonstration rather than precision mission-design results.

## 🖥️ Running Locally

### 1. Create a virtual environment

```bash
python -m venv .venv
```

### 2. Activate it

**macOS/Linux**
```bash
source .venv/bin/activate
```

**Windows**
```bash
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Start the Streamlit application

```bash
streamlit run app.py
```

Then open the local Streamlit address displayed in the terminal.

## 🎬 Demo Video

**Loom demo:** [Watch the 2–3 minute demo](https://www.loom.com/share/8d3349e686b14c23b38e693e5816283d)

The required 2–3 minute Loom walkthrough should:

1. Introduce the simulator and the CR3BP model.
2. Show the default Earth–Moon-like parameters.
3. Point out the calculated L1–L5 positions.
4. Select **L4** and run the satellite experiment with a small perturbation.
5. Show that the satellite remains in the local neighborhood.
6. Select **L1** and run the same experiment.
7. Show that the satellite moves substantially away.
8. Briefly explain the assumptions and limitations.

A ready-to-read script is included in [`DEMO_SCRIPT.md`](DEMO_SCRIPT.md).

## 📁 Project Structure

```text
Lagrange_Point_Simulator_CosmicCode2026/
├── app.py              # Streamlit interface, visualizations and experiment
├── physics.py          # CR3BP equations, Lagrange points and RK4 integration
├── test_points.py      # Simple calculation check for L1–L5
├── requirements.txt    # Python dependencies
├── README.md           # Project documentation
└── DEMO_SCRIPT.md      # 2–3 minute Loom presentation script
```

## ⚙️ Main Physics

The normalized mass parameter is

```text
μ = m2 / (m1 + m2)
```

The primaries are placed at:

```text
Primary 1 = (-μ, 0)
Primary 2 = (1-μ, 0)
```

The rotating-frame satellite equations are integrated numerically using RK4.

The classical triangular-point stability threshold used by the application is approximately:

```text
μ < 0.0385208965
```

Therefore, for the default Earth–Moon-like mass ratio, L4 and L5 are classified as stable, while L1–L3 are classified as unstable.

## ⚠️ Assumptions and Limitations

This is a **scientific demonstration**, not a high-fidelity mission-design tool.

The model assumes:

- circular primary orbits
- point-mass primaries
- a massless satellite
- the ideal circular restricted three-body problem
- a rotating reference frame
- normalized numerical units for the trajectory integration

Real spacecraft mission design would also need effects such as orbital eccentricity, non-spherical gravity fields, additional celestial bodies, solar radiation pressure, and accurate ephemeris data.

## 🤖 AI-Use Note

The implementation should be reviewed and understood by the team before submission. Any hackathon-specific AI disclosure requirements should also be followed.

## 🏁 Submission Checklist

Before submitting:

- [ ] Push the complete source code to GitHub.
- [ ] Confirm `README.md` explains the approach, dependencies and run instructions.
- [ ] Record the required **2–3 minute Loom** demo.
- [ ] Replace `PASTE_YOUR_LOOM_LINK_HERE` in this README with the actual Loom URL.
- [ ] Push the updated README to GitHub.
- [ ] Submit the GitHub repository link in the required Google Form.
- [ ] Confirm the Loom link is accessible to the judges.
