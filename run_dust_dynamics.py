from pathlib import Path
import json,numpy as np,matplotlib.pyplot as plt
from parameters import Parameters
from disk_structure import radial_structure,gas_scale_height,gas_midplane_density
from dust_dynamics import mean_free_path,is_epstein_regime,stopping_time_epstein,stokes_number
def main():
    p=Parameters(); out=Path("outputs"); out.mkdir(exist_ok=True)
    r_pc=np.linspace(p.r_in_pc,p.r_out_pc,250); d=radial_structure(r_pc,p)
    np.savez(out/"gas_structure_profiles.npz",**d)
    # Illustrative, not paper-measured grain inputs:
    a=1e-6; rho_s=1000.; sigmol=2e-19; r=3*p.pc
    H=float(gas_scale_height(r,p)); rho=float(gas_midplane_density(r,p))
    mfp=float(mean_free_path(r,0,p,molecular_cross_section_m2=sigmol))
    ep=bool(is_epstein_regime(a,r,0,p,molecular_cross_section_m2=sigmol))
    ts=float(stopping_time_epstein(a,rho_s,r,0,p,molecular_cross_section_m2=sigmol)) if ep else None
    st=float(stokes_number(ts,r,p)) if ts is not None else None
    summary={"radius_pc":3.,"temperature_K":p.T_K,"scale_height_m":H,
      "midplane_density_kg_m3":rho,"mean_free_path_m":mfp,
      "illustrative_grain_radius_m":a,"illustrative_solid_density_kg_m3":rho_s,
      "epstein_regime":ep,"stopping_time_s":ts,"stokes_number":st,
      "caveats":["1 micron grain size and 1000 kg/m^3 solid density are illustrative.",
      "2e-19 m^2 molecular cross-section is a placeholder.",
      "Gaussian isothermal gas; no turbulence, growth, fragmentation, radial drift, or dust feedback."]}
    (out/"dust_dynamics_summary.json").write_text(json.dumps(summary,indent=2))
    for key,y,label,title,filename,log in [
      ("scale_height_m",d["scale_height_m"]/p.pc,"Scale height (pc)","CND gas scale height","gas_scale_height.png",False),
      ("midplane_density_kg_m3",d["midplane_density_kg_m3"],r"Midplane density (kg m$^{-3}$)","CND midplane gas density","gas_midplane_density.png",True)]:
        fig,ax=plt.subplots(figsize=(8,5)); ax.plot(r_pc,y); ax.set(xlabel="Radius (pc)",ylabel=label,title=title)
        if log: ax.set_yscale("log")
        ax.grid(alpha=.25); fig.tight_layout(); fig.savefig(out/filename,dpi=250); plt.close(fig)
    print(json.dumps(summary,indent=2))
if __name__=="__main__": main()
