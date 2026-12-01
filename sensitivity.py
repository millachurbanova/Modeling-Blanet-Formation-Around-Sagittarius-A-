import numpy as np
import matplotlib.pyplot as plt

import parameters
import physics


def test_cnd_mass_sensitivity():

    original_mass = parameters.CND_MASS

    mass_factors = [0.25, 0.5, 1.0, 2.0, 4.0]

    radii = np.linspace(
        parameters.CND_INNER_RADIUS,
        parameters.CND_OUTER_RADIUS,
        500
    )

    plt.figure(figsize=(9, 6))

    for factor in mass_factors:

        parameters.CND_MASS = original_mass * factor

        q_values = []

        for radius in radii:
            q = physics.calculate_toomre_q(radius)
            q_values.append(q)

        plt.plot(
            radii,
            q_values,
            label=f"{factor}x baseline CND mass"
        )

    parameters.CND_MASS = original_mass

    plt.axhline(
        y=1,
        linestyle="--",
        label="Q = 1 threshold"
    )

    plt.xlabel("Radius (pc)")
    plt.ylabel("Toomre Q")
    plt.title("Toomre Q Sensitivity to CND Mass")

    plt.legend()
    plt.grid(True)

    plt.tight_layout()

    plt.savefig("results/mass_sensitivity.png", dpi=300)

    plt.show()


if __name__ == "__main__":
    test_cnd_mass_sensitivity()