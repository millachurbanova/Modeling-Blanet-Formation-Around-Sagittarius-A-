"""Reproduce manuscript Figures 1 and 2 using the validated gas-Toomre model."""
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

from parameters import Parameters
from physics import toomre_q

def figure1_mass_sweep(output_dir="outputs", n=400):
    """Figure 1: Q(r) for 1e4, 1e5, and 3e5 solar-mass CND models at 350 K."""
    p = Parameters()
    radii_pc = np.linspace(p.r_in_pc, p.r_out_pc, n)
    radii_m = radii_pc * p.pc

    masses = [1e4, 1e5, 3e5]
    fig, ax = plt.subplots(figsize=(8.2, 5.2))
    for mass in masses:
        p_mass = p.__class__(M_CND_solar=mass)
        q = toomre_q(radii_m, p_mass, T_K=350.0)
        ax.plot(radii_pc, q, linewidth=2, label=rf"$M_{{CND}}={mass:.0e}\ M_\odot$")
    ax.axhline(1, linestyle="--", linewidth=1.2, label=r"$Q=1$")
    ax.axhline(2, linestyle=":", linewidth=1.2, label=r"$Q=2$")
    ax.set_xlabel("Radius (pc)")
    ax.set_ylabel(r"Toomre $Q_{gas}$")
    ax.set_title("Gas Toomre Q across the CND — CND mass sweep (T = 350 K)")
    ax.set_xlim(p.r_in_pc, p.r_out_pc)
    ax.set_ylim(bottom=0)
    ax.grid(alpha=0.25)
    ax.legend()
    fig.tight_layout()
    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)
    fig.savefig(out / "figure1_q_vs_radius_mass.png", dpi=300)
    plt.close(fig)
    return {"masses_solar": masses}

def figure2_temperature_sweep(output_dir="outputs", n=400):
    """Figure 2: Q(r) for 200, 350, and 500 K at the standard 1e4 Msun."""
    p = Parameters()
    radii_pc = np.linspace(p.r_in_pc, p.r_out_pc, n)
    radii_m = radii_pc * p.pc

    temperatures = [200.0, 350.0, 500.0]
    fig, ax = plt.subplots(figsize=(8.2, 5.2))
    for temp in temperatures:
        q = toomre_q(radii_m, p, T_K=temp)
        ax.plot(radii_pc, q, linewidth=2, label=rf"$T={temp:.0f}\ \mathrm{{K}}$")
    ax.axhline(1, linestyle="--", linewidth=1.2, label=r"$Q=1$")
    ax.axhline(2, linestyle=":", linewidth=1.2, label=r"$Q=2$")
    ax.set_xlabel("Radius (pc)")
    ax.set_ylabel(r"Toomre $Q_{gas}$")
    ax.set_title(r"Gas Toomre Q across the CND ($M_{CND}=10^4 M_\odot$)")
    ax.set_xlim(p.r_in_pc, p.r_out_pc)
    ax.set_ylim(bottom=0)
    ax.grid(alpha=0.25)
    ax.legend()
    fig.tight_layout()
    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)
    fig.savefig(out / "figure2_q_vs_radius_temperature.png", dpi=300)
    plt.close(fig)
    return {"temperatures_K": temperatures}

def endpoint_table():
    """Return exact model endpoints for audit against manuscript prose."""
    p = Parameters()
    rows = []
    for mass in [1e4, 1e5, 3e5]:
        pm = p.__class__(M_CND_solar=mass)
        qin = float(toomre_q(p.r_in, pm, T_K=350.0))
        qout = float(toomre_q(p.r_out, pm, T_K=350.0))
        rows.append({"sweep":"mass", "value":mass, "Q_1p5pc":qin, "Q_7pc":qout})
    for temp in [200.0, 350.0, 500.0]:
        qin = float(toomre_q(p.r_in, p, T_K=temp))
        qout = float(toomre_q(p.r_out, p, T_K=temp))
        rows.append({"sweep":"temperature", "value":temp, "Q_1p5pc":qin, "Q_7pc":qout})
    return rows

if __name__ == "__main__":
    import csv, json
    figure1_mass_sweep()
    figure2_temperature_sweep()
    rows = endpoint_table()
    Path("outputs").mkdir(exist_ok=True)
    with open("outputs/q_endpoint_values.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)
    Path("outputs/q_endpoint_values.json").write_text(json.dumps(rows, indent=2))
    print(json.dumps(rows, indent=2))
