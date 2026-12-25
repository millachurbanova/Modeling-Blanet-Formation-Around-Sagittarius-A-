import csv
from pathlib import Path
from dataclasses import replace
from parameters import Disk
from physics import snow_pc
from simulation import radial_screen

def write_csv(path, rows):
    with path.open('w', newline='') as f:
        w=csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)

def main():
    out=Path('results'); out.mkdir(exist_ok=True)
    d=Disk()
    rows=radial_screen(d)
    write_csv(out/'baseline.csv',rows)
    print('Snow line (pc):',snow_pc(d))
    for field, values in {'gas_mass_solar':[1e4,3e4,1e5], 'temperature_k':[200,350,500], 'dust_to_gas':[0.005,0.01,0.03], 'lx_erg_s':[3.6e33,1e39,1e41]}.items():
        allrows=[]
        for value in values:
            case=replace(d, **{field:value})
            for row in radial_screen(case):
                allrows.append(dict(parameter=field, value=value, **row))
        write_csv(out/(field+'.csv'),allrows)
    print('CSV files written to',out.resolve())

if __name__=='__main__': main()
