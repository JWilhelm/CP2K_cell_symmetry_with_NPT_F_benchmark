#!/usr/bin/env python3
"""96 inputs: every value of &CELL SYMMETRY (and SYMMETRY absent) with every value of VIRIAL (NPT_F) and with the
uniaxial shock ensemble MSST. Set fixed before the first run. Solid argon, 256 atoms, 40 K, 4000 steps of 5 fs;
the crystal is strained by at most 1 % / 2 degrees such that the start cell has the requested symmetry.
Usage: make_inputs_all_combinations.py <an argon_solid input as template> <output folder>"""
import os, re, sys
template = open(sys.argv[1]).read()
CELLS = {  # a, b, c in angstrom, alpha, beta, gamma in degrees
    "absent": (21.2, 21.2, 21.2, 90, 90, 90), "TRICLINIC": (21.4, 21.2, 21.0, 89, 88, 91),
    "MONOCLINIC": (21.4, 21.2, 21.0, 90, 88, 90), "MONOCLINIC_GAMMA_AB": (21.3, 21.3, 21.0, 90, 90, 88),
    "ORTHORHOMBIC": (21.4, 21.2, 21.0, 90, 90, 90), "TETRAGONAL_AB": (21.3, 21.3, 21.0, 90, 90, 90),
    "TETRAGONAL_AC": (21.3, 21.0, 21.3, 90, 90, 90), "TETRAGONAL_BC": (21.0, 21.3, 21.3, 90, 90, 90),
    "RHOMBOHEDRAL": (21.2, 21.2, 21.2, 88, 88, 88), "CUBIC": (21.2, 21.2, 21.2, 90, 90, 90),
    "HEXAGONAL_GAMMA_60": None, "HEXAGONAL_GAMMA_120": None}
fcc = [((i+x)/4, (j+y)/4, (k+z)/4) for i in range(4) for j in range(4) for k in range(4)
       for x, y, z in ((0, 0, 0), (0, .5, .5), (.5, 0, .5), (.5, .5, 0))]
A = 5.30
def hexagonal(gamma):
    n, m, points = 7, 3, []
    for i in range(n):
        for j in range(n):
            for k in range(m):
                for l in range(3):   # stacking A B C of the close-packed planes
                    s = 1/3 if gamma == 60 else 2/3
                    points.append(((i + l*s)/n, (j + l/3)/n, (k + l/3)/m))
    return (n*A/2**.5, n*A/2**.5, m*A*3**.5, 90, 90, gamma), points
count = 0
for symmetry, cell in CELLS.items():
    points = fcc
    if cell is None: cell, points = hexagonal(int(symmetry.split("_")[-1]))
    lines = ["    &CELL", "      ABC [angstrom] %.6f %.6f %.6f" % cell[:3], "      ALPHA_BETA_GAMMA [deg] %g %g %g" % cell[3:]]
    if symmetry != "absent": lines.append("      SYMMETRY " + symmetry)
    lines += ["    &END CELL", "    &COORD", "      SCALED"] + ["      Ar %.8f %.8f %.8f" % p for p in points] + ["    &END COORD"]
    text = re.sub(r"    &CELL\n +ABC.*?&END COORD", lambda m: "\n".join(lines), template, flags=re.S)
    text = re.sub(r"STEPS \d+", "STEPS 4000", text); text = re.sub(r"    &RESTART_HISTORY ON.*?&END RESTART_HISTORY\n", "", text, flags=re.S)
    for motion in ("XYZ", "XY", "XZ", "YZ", "X", "Y", "Z", "MSST"):
        if motion == "MSST":
            t = re.sub(r"    &BAROSTAT.*?&END BAROSTAT\n", "    &BAROSTAT\n      &PRINT\n        &ENERGY\n          &EACH\n            MD 50\n"
                       "          &END EACH\n        &END ENERGY\n      &END PRINT\n    &END BAROSTAT\n    &MSST\n      CMASS 6876495.9\n"
                       "      PRESSURE [bar] 1.0\n      V_SHOCK [m*s^-1] 2000.0\n    &END MSST\n", text, flags=re.S)
            t = t.replace("ENSEMBLE NPT_F", "ENSEMBLE MSST").replace("TIMESTEP [fs] 5.0", "TIMESTEP [fs] 2.0")
        else:
            t = re.sub(r"VIRIAL \w+", "VIRIAL " + motion, text)
        d = f"{sys.argv[2]}/symmetry_{symmetry}/{motion}"; os.makedirs(d, exist_ok=True)
        open(d + "/run.inp", "w").write(t); count += 1
print(count, "inputs")
