
import numpy as np
from scipy.optimize import brentq

G = 6.67430e-11
L4_L5_STABILITY_LIMIT = 0.0385208965

def normalized_mass_parameter(m1, m2):
    total = m1 + m2
    if total <= 0:
        raise ValueError("Masses must be positive.")
    return m2 / total

def cr3bp_coordinates(m1, m2):
    """Return normalized rotating-frame coordinates of the primaries.

    Distance between primaries is 1. The barycenter is at x=0.
    Primary 1 is at (-mu, 0), primary 2 at (1-mu, 0).
    """
    mu = normalized_mass_parameter(m1, m2)
    return (-mu, 0.0), (1.0 - mu, 0.0), mu

def _collinear_equilibrium_function(x, mu):
    r1 = abs(x + mu)
    r2 = abs(x - (1.0 - mu))
    return x - (1.0 - mu) * (x + mu) / r1**3 - mu * (x - (1.0 - mu)) / r2**3

def _root_in_interval(mu, a, b):
    # Avoid singular endpoints.
    eps = 1e-10
    left = a + eps if np.isfinite(a) else a
    right = b - eps if np.isfinite(b) else b
    return brentq(lambda x: _collinear_equilibrium_function(x, mu), left, right,
                  xtol=1e-13, rtol=1e-13, maxiter=300)

def lagrange_points(m1, m2):
    """Calculate L1-L5 in normalized rotating-frame coordinates."""
    _, _, mu = cr3bp_coordinates(m1, m2)
    x1 = -mu
    x2 = 1.0 - mu

    # L1 lies between primaries, L2 beyond primary 2, L3 beyond primary 1.
    L1 = (_root_in_interval(mu, x1, x2), 0.0)
    L2 = (_root_in_interval(mu, x2, max(3.0, x2 + 1.0)), 0.0)

    # For L3, bracket farther left. The function is well behaved there.
    left = -2.5
    while _collinear_equilibrium_function(left, mu) * _collinear_equilibrium_function(x1 - 1e-8, mu) > 0:
        left *= 2.0
    L3 = (_root_in_interval(mu, left, x1), 0.0)

    L4 = (0.5 - mu, np.sqrt(3.0) / 2.0)
    L5 = (0.5 - mu, -np.sqrt(3.0) / 2.0)

    return {
        "L1": np.array(L1, dtype=float),
        "L2": np.array(L2, dtype=float),
        "L3": np.array(L3, dtype=float),
        "L4": np.array(L4, dtype=float),
        "L5": np.array(L5, dtype=float),
    }

def stability_status(m1, m2):
    mu = normalized_mass_parameter(m1, m2)
    stable = mu < L4_L5_STABILITY_LIMIT
    return {
        "mu": mu,
        "L1": "Unstable",
        "L2": "Unstable",
        "L3": "Unstable",
        "L4": "Stable (for this mass ratio)" if stable else "Unstable (mass ratio above threshold)",
        "L5": "Stable (for this mass ratio)" if stable else "Unstable (mass ratio above threshold)",
    }

def normalized_to_physical(point, distance_m):
    return np.asarray(point) * distance_m

def cr3bp_acceleration(state, mu):
    """Rotating-frame CR3BP first-order state derivative.

    State = [x, y, vx, vy], with time normalized so the primaries
    have angular speed n=1.
    """
    x, y, vx, vy = state
    r1 = np.sqrt((x + mu)**2 + y*y)
    r2 = np.sqrt((x - 1 + mu)**2 + y*y)

    # Prevent division by zero if a trajectory hits a primary.
    r1 = max(r1, 1e-9)
    r2 = max(r2, 1e-9)

    ax = x + 2.0*vy - (1.0-mu)*(x+mu)/r1**3 - mu*(x-1+mu)/r2**3
    ay = y - 2.0*vx - (1.0-mu)*y/r1**3 - mu*y/r2**3
    return np.array([vx, vy, ax, ay], dtype=float)

def rk4_step(state, dt, mu):
    k1 = cr3bp_acceleration(state, mu)
    k2 = cr3bp_acceleration(state + 0.5*dt*k1, mu)
    k3 = cr3bp_acceleration(state + 0.5*dt*k2, mu)
    k4 = cr3bp_acceleration(state + dt*k3, mu)
    return state + (dt/6.0)*(k1 + 2*k2 + 2*k3 + k4)

def simulate_satellite(point, m1, m2, duration=20.0, steps=5000,
                        position_perturbation=0.0, velocity_perturbation=0.0):
    """Simulate a test satellite in the normalized rotating frame."""
    mu = normalized_mass_parameter(m1, m2)
    point = np.asarray(point, dtype=float)
    # Perturb along x and y so exact equilibria can be stress-tested.
    state = np.array([
        point[0] + position_perturbation,
        point[1] + 0.5*position_perturbation,
        velocity_perturbation,
        -0.5*velocity_perturbation
    ], dtype=float)

    times = np.linspace(0.0, duration, steps)
    dt = times[1] - times[0]
    states = np.empty((steps, 4), dtype=float)
    states[0] = state

    for i in range(1, steps):
        states[i] = rk4_step(states[i-1], dt, mu)
        # Stop runaway/near-collision trajectories gracefully.
        if not np.all(np.isfinite(states[i])) or np.linalg.norm(states[i, :2]) > 50:
            states[i:] = states[i-1]
            break

    return times, states

def characteristic_time(m1, m2, distance_m):
    """Orbital period of the circular two-primary system in seconds."""
    omega = np.sqrt(G*(m1+m2)/(distance_m**3))
    return 2*np.pi/omega

def format_si(value):
    value = float(value)
    units = [("km", 1e3), ("m", 1.0)]
    if abs(value) >= 1e3:
        return f"{value/1e3:,.3f} km"
    return f"{value:,.3f} m"
