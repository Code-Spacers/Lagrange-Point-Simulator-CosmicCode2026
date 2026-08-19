
import numpy as np
import matplotlib.pyplot as plt
import streamlit as st

from physics import (
    lagrange_points, cr3bp_coordinates, stability_status,
    normalized_to_physical, simulate_satellite, characteristic_time
)

st.set_page_config(page_title="Lagrange Point Simulator", page_icon="🛰️", layout="wide")

st.title("🛰️ Lagrange Point Simulator")
st.caption("Interactive restricted three-body simulation • normalized rotating frame")

with st.sidebar:
    st.header("System Parameters")
    m1 = st.number_input("Primary 1 mass (kg)", min_value=1e10, value=5.972e24, format="%.4e")
    m2 = st.number_input("Primary 2 mass (kg)", min_value=1e10, value=7.342e22, format="%.4e")
    distance_km = st.number_input("Distance between primaries (km)", min_value=1000.0, value=384400.0, step=1000.0)

    st.divider()
    st.header("Satellite Experiment")
    selected = st.selectbox("Lagrange point", ["L1", "L2", "L3", "L4", "L5"])
    duration = st.slider("Simulation time (normalized units)", 2.0, 60.0, 20.0, 1.0)
    steps = st.slider("Integration steps", 1000, 12000, 5000, 500)
    pos_pert = st.slider("Position perturbation", 0.0, 0.02, 0.001, 0.0005, format="%.4f")
    vel_pert = st.slider("Velocity perturbation", 0.0, 0.02, 0.001, 0.0005, format="%.4f")

distance_m = distance_km * 1000.0
points = lagrange_points(m1, m2)
(primary1, primary2, mu) = cr3bp_coordinates(m1, m2)
status = stability_status(m1, m2)

T = characteristic_time(m1, m2, distance_m)
period_days = T / 86400.0

c1, c2, c3, c4 = st.columns(4)
c1.metric("Mass ratio μ", f"{mu:.6f}")
c2.metric("Primary separation", f"{distance_km:,.0f} km")
c3.metric("System period", f"{period_days:.2f} days")
c4.metric("L4/L5 condition", "Stable" if "Stable" in status["L4"] else "Unstable")

st.markdown(
    "**Model:** two massive primaries orbit their barycenter on circular orbits; "
    "the satellite is treated as a negligible-mass test particle. "
    "The Lagrange points are calculated in the co-rotating frame."
)

left, right = st.columns([1.8, 1])

with left:
    fig, ax = plt.subplots(figsize=(9, 6))
    ax.axhline(0, linewidth=0.7)
    ax.axvline(0, linewidth=0.5)

    # Primaries
    ax.scatter([primary1[0]], [0], s=420, label="Primary 1")
    ax.scatter([primary2[0]], [0], s=180, label="Primary 2")

    for name, p in points.items():
        marker = "o" if name in ("L1", "L2", "L3") else "D"
        ax.scatter([p[0]], [p[1]], s=55, marker=marker)
        ax.annotate(name, (p[0], p[1]), xytext=(7, 7), textcoords="offset points", fontsize=10)

    # Current satellite initial position
    sp = points[selected]
    satellite_initial = np.array([sp[0] + pos_pert, sp[1] + 0.5*pos_pert])
    ax.scatter([satellite_initial[0]], [satellite_initial[1]], s=70, marker="*", label="Satellite start")

    ax.set_xlabel("x (normalized)")
    ax.set_ylabel("y (normalized)")
    ax.set_title("Lagrange points in the rotating frame")
    ax.set_aspect("equal", adjustable="box")
    ax.grid(alpha=0.2)
    ax.legend(loc="upper right")
    st.pyplot(fig, clear_figure=True)

with right:
    st.subheader(f"{selected} details")
    p = points[selected]
    physical = normalized_to_physical(p, distance_m)

    st.write(f"**Normalized coordinates:** ({p[0]:.8f}, {p[1]:.8f})")
    st.write(f"**Physical x:** {physical[0]/1000:,.2f} km")
    st.write(f"**Physical y:** {physical[1]/1000:,.2f} km")
    st.write(f"**Behavior:** {status[selected]}")

    st.subheader("All points")
    rows = []
    for name, point in points.items():
        rows.append({
            "Point": name,
            "x": f"{point[0]:.6f}",
            "y": f"{point[1]:.6f}",
            "Status": status[name]
        })
    st.dataframe(rows, use_container_width=True, hide_index=True)

st.divider()
st.header("Satellite trajectory experiment")
st.write(
    "The satellite starts near the selected point. A small perturbation is applied "
    "so the simulation can reveal the local behavior instead of remaining exactly at an equilibrium."
)

if st.button("▶ Run satellite simulation", type="primary", use_container_width=True):
    with st.spinner("Integrating the restricted three-body equations..."):
        times, states = simulate_satellite(
            points[selected], m1, m2,
            duration=duration, steps=steps,
            position_perturbation=pos_pert,
            velocity_perturbation=vel_pert
        )

    fig2, ax2 = plt.subplots(figsize=(10, 6))
    ax2.plot(states[:, 0], states[:, 1], linewidth=1.2, label="Satellite trajectory")
    ax2.scatter([primary1[0], primary2[0]], [0, 0], s=[420, 180], label="Primaries")
    ax2.scatter([points[selected][0]], [points[selected][1]], s=80, marker="x", label=selected)
    ax2.scatter([states[0, 0]], [states[0, 1]], s=60, marker="o", label="Start")
    ax2.set_xlabel("x (normalized)")
    ax2.set_ylabel("y (normalized)")
    ax2.set_title(f"Satellite near {selected}")
    ax2.set_aspect("equal", adjustable="box")
    ax2.grid(alpha=0.2)
    ax2.legend()
    st.pyplot(fig2, clear_figure=True)

    max_distance = np.max(np.linalg.norm(states[:, :2] - points[selected], axis=1))
    st.metric("Maximum distance from selected L-point", f"{max_distance:.6f} normalized units")

    if max_distance > 0.2:
        st.warning("The perturbed satellite moved substantially away from the equilibrium region.")
    else:
        st.success("The satellite remained in the local neighborhood during this run.")

st.divider()
st.subheader("Physics notes")
st.markdown(
    """
- **L1, L2, L3:** collinear equilibrium points; they are locally unstable in the ideal circular restricted three-body model.
- **L4, L5:** triangular equilibrium points. Their linear stability depends on the mass ratio μ; this app uses the classical critical value μ ≈ 0.0385209.
- The visualization uses **normalized units** so the equations remain numerically well-conditioned. Physical distances are obtained by multiplying normalized coordinates by the primary separation.
- The satellite has negligible mass, so it does not alter the motion of the two primaries.
"""
)
