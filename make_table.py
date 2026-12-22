#!/usr/bin/env python3
"""Table of all 192 inputs: change of the conserved energy from the first to the last printed step and its range (meV/atom), or
how the run ended; counts at the end; compares the energies of the first two versions digit by digit."""
import glob, os, re
HARTREE_IN_MEV = 27211.386
LIMIT = 1.0   # meV/atom: largest change of the conserved energy from start to end that counts as "conserved"
VERSIONS = ("current_master", "stop_with_message", "velocities_projected")
ONE_AXIS = {"ORTHORHOMBIC": "XYZ", "MONOCLINIC": "XYZ", "TETRAGONAL_AC": "Y", "TETRAGONAL_BC": "X", "CUBIC": "", "RHOMBOHEDRAL": ""}

def outcome(folder, steps, atoms):
    messages = open(folder + "/messages.txt").read()
    if "requested cell SYMMETRY" in messages or "barostat_types.F:" in messages: return "stops at the start", None
    energies = []
    if os.path.exists(folder + "/run-1.ener"):
        for line in open(folder + "/run-1.ener"):
            fields = line.split()
            if line[0] != "#" and len(fields) >= 6: energies.append((int(fields[0]), float(fields[5])))
    if not energies: return "aborts before the first output", None
    if energies[-1][0] < steps: return f"aborts after step {energies[-1][0]}", None
    values = [e for _, e in energies]
    change = (values[-1] - values[0])*HARTREE_IN_MEV/atoms
    return f"{change:+.3f} ({(max(values) - min(values))*HARTREE_IN_MEV/atoms:.3f})", abs(change)

def printed_energies(folder):   # all columns but the CPU time
    return [line.split()[:-1] for line in open(folder + "/run-1.ener")]

rows, counts, same, different = [], {}, 0, []
for path in sorted(glob.glob("cases/**/run.inp", recursive=True) + glob.glob("extra/**/run.inp", recursive=True)
                   + glob.glob("all_combinations/**/run.inp", recursive=True)):
    folder = os.path.dirname(path); text = open(path).read()
    steps = int(re.search(r"STEPS (\d+)", text).group(1))
    atoms = 192 if "water" in folder else len(re.findall(r"^ +[A-Z][A-Za-z]? +-?\d+\.\d+ +-?\d+\.\d+ +-?\d+\.\d+", text, re.M))
    symmetry = re.search(r"^ +SYMMETRY (\w+)", text, re.M); symmetry = symmetry.group(1) if symmetry else "absent"
    motion = "X" if "ENSEMBLE MSST" in text else re.search(r"VIRIAL (\w+)", text).group(1)
    keeps = symmetry in ("absent", "TRICLINIC") or (len(motion) == 1 and motion in ONE_AXIS.get(symmetry, "Z"))
    kind = "symmetry kept by the motion" if keeps else "symmetry broken by the motion"
    results = [outcome(f"{folder}/{v}", steps, atoms) if os.path.exists(f"{folder}/{v}/done") else ("not run", None) for v in VERSIONS]
    rows.append((folder, atoms, kind, *[r[0] for r in results]))
    if keeps and results[1][0] != "not run":
        if printed_energies(folder + "/current_master") == printed_energies(folder + "/stop_with_message"): same += 1
        else: different.append(folder)
    for v, (text_, change) in zip(VERSIONS, results):
        c = counts.setdefault((kind, v), [0, 0, 0, 0, 0]); c[0] += 1
        if text_.startswith("stops"): c[1] += 1
        elif text_.startswith("aborts"): c[2] += 1
        elif text_ == "not run": c[4] += 1
        elif change <= LIMIT: c[3] += 1
with open("table_all_cases.md", "w") as f:
    f.write("Change of the conserved energy from the first to the last step in meV/atom (in brackets: its range over the run), or how the run ended.\n\n"
            "| input | atoms | motion of the cell | current CP2K master | this pull request (stops with a message) | "
            "comparison: symmetry-breaking velocities removed |\n|---|---|---|---|---|---|\n")
    for r in rows: f.write("| " + " | ".join(map(str, r)) + " |\n")
    f.write(f"\n## Counts\n\n| motion of the cell | version | inputs | stop at the start | abort later | finish, change up to {LIMIT} meV/atom | "
            "finish, larger change | not run |\n|---|---|---|---|---|---|---|---|\n")
    for (kind, v), (n, stop, abort, good, missing) in sorted(counts.items()):
        f.write(f"| {kind} | {v} | {n} | {stop} | {abort} | {good} | {n - stop - abort - good - missing} | {missing} |\n")
    f.write(f"\nMotion that keeps the symmetry, this pull request against the current CP2K master: the energies of all printed steps agree in "
            f"every digit in {same} of {same + len(different)} runs. Not identical: {', '.join(different) or 'none'}.\n")
print(open("table_all_cases.md").read().split("## Counts")[1])
