import numpy as np
import matplotlib.pyplot as plt
import os

import parameters
import physics


def test_temperature_sensitivity():

    original_temperature = parameters.GAS_TEMPERATURE

    temperature_factors = [0.25, 0.5, 1.0, 2.0, 4.0]

    radii = np.linspace(
        parameters.CND_INNER_RADIUS,
        parameters.CND_OUTER_RADIUS,
        500
    )

    plt.figure(figsize=(9, 6))

    try:

        for factor in temperature_factors:

            parameters.GAS_TEMPERATURE = original_temperature * factor

            q_values = []

            print("Temperature:", parameters.GAS_TEMPERATURE)
            print("Q at 3 pc:", physics.calculate_toomre_q(3.0))

            for radius in radii:
                q = physics.calculate_toomre_q(radius)
                q_values.append(q)

            actual_temperature = original_temperature * factor

            plt.plot(
                radii,
                q_values,
                label=f"{actual_temperature:.0f} K"
            )

    finally:

        parameters.GAS_TEMPERATURE = original_temperature

    plt.axhline(
        y=1,
        linestyle="--",
        label="Q = 1 threshold"
    )

    plt.xlabel("Radius (pc)")
    plt.ylabel("Toomre Q")
    plt.title("Toomre Q Sensitivity to Gas Temperature")

    plt.legend(title="Temperature")
    plt.grid(True)

    plt.tight_layout()

    os.makedirs("results", exist_ok=True)

    plt.savefig("results/temperature_sensitivity.png", dpi=300)

    plt.show()


if __name__ == "__main__":
    test_temperature_sensitivity()