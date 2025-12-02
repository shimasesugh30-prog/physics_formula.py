import sys


# --- Formula Functions ---

def momentum_mass_velocity():
    # Formula: p = m * v (Momentum)
    print("\n--- Formula: p = m * v (Momentum) ---")
    m = float(input("Enter Mass (m): "))
    v = float(input("Enter Velocity (v): "))
    p = m * v
    print(f"\nResult: Momentum (p) = {p:.2f}")


def pressure_depth():
    # Formula: P = rho * g * h (Fluid Pressure)
    print("\n--- Formula: P = rho * g * h (Fluid Pressure) ---")
    # Using rho (density) of water as a common example
    rho = 1000.0  # Density of water (kg/m^3)
    g = 9.81  # Acceleration due to gravity (m/s^2)

    print(f"Using standard values: Density (rho)={rho}, Gravity (g)={g}")
    h = float(input("Enter Depth (h) in meters: "))

    if h < 0:
        print("\nError: Depth (h) must be zero or positive!")
        return

    P = rho * g * h
    print(f"\nResult: Fluid Pressure (P) = {P:.2f}")


def average_acceleration():
    # Formula: a = (v_f - v_i) / t (Average Acceleration)
    print("\n--- Formula: a = (v_f - v_i) / t (Average Acceleration) ---")
    v_f = float(input("Enter Final Velocity (v_f): "))
    v_i = float(input("Enter Initial Velocity (v_i): "))
    t = float(input("Enter Time (t): "))

    if t == 0:
        print("\nError: Time (t) cannot be zero!")
        return

    a = (v_f - v_i) / t
    print(f"\nResult: Average Acceleration (a) = {a:.2f}")


def potential_energy():
    # Formula: PE = m * g * h (Gravitational Potential Energy)
    print("\n--- Formula: PE = m * g * h (Potential Energy) ---")
    g = 9.81  # Acceleration due to gravity (m/s^2)
    print(f"Using standard Gravity (g)={g}")

    m = float(input("Enter Mass (m): "))
    h = float(input("Enter Height (h): "))

    PE = m * g * h
    print(f"\nResult: Potential Energy (PE) = {PE:.2f}")


def heat_energy():
    # Formula: Q = m * c * ΔT (Heat Energy)
    print("\n--- Formula: Q = m * c * ΔT (Heat Energy) ---")
    c = 4186  # Specific heat capacity of water (J/kg°C)
    print(f"Using Specific Heat Capacity of Water (c)={c}")

    m = float(input("Enter Mass (m): "))
    dT = float(input("Enter Temperature Change (ΔT): "))

    Q = m * c * dT
    print(f"\nResult: Heat Energy (Q) = {Q:.2f}")


# --- Main Program Logic (Runs Once) ---

def run_calculator_once():
    """Controls user interaction, runs one function, and exits."""

    options = {
        '1': ("Momentum (p = m * v)", momentum_mass_velocity),
        '2': ("Fluid Pressure (P = rho * g * h)", pressure_depth),
        '3': ("Average Acceleration (a = (v_f - v_i) / t)", average_acceleration),
        '4': ("Potential Energy (PE = m * g * h)", potential_energy),
        '5': ("Heat Energy (Q = m * c * ΔT)", heat_energy)
    }

    print("\n--- Intro to Python Physics Calculator (Set 2) ---")
    print("Choose a formula to calculate:")

    for key, (name, _) in options.items():
        print(f"[{key}] {name}")

    choice = input("Select a number (1-5): ").strip()

    if choice in options:
        try:
            options[choice][1]()
        except ValueError:
            print("\nError: Invalid input. Please enter only numerical values.")
    else:
        print("\nError: Invalid selection. Program ending.")


if __name__ == "__main__":
    run_calculator_once()
    sys.exit()