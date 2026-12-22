# MD with a moving cell and the keyword SYMMETRY of the section &CELL (CP2K)

**What is wrong.** In an MD with a moving cell (`NPT_F`, `NPE_F`, `MSST`), CP2K applies `&CELL SYMMETRY` to the cell again after every step. The atoms and the barostat follow the full motion of the cell, also the part that `SYMMETRY` then removes from the cell. The energy is then not conserved, and most runs abort after a short time with a message that does not name the cause. Motions that keep the symmetry by themselves (e.g. `ORTHORHOMBIC` with `VIRIAL Z`) are not affected.

**Pull request.** The MD stops at the start with a clear message if the motion of the cell does not keep the requested symmetry.

## Test set (192 inputs, fixed before the first run, nothing removed)

- `all_combinations/` (96): solid argon, 4000 steps; 11 values of `SYMMETRY` and no `SYMMETRY`, each with the 7 values of `VIRIAL` (`NPT_F`) and with `MSST`. `TETRAGONAL` and `HEXAGONAL` are other names of `TETRAGONAL_AB` and `HEXAGONAL_GAMMA_60`; `NONE` is the default.
- `cases/` (84): solid argon (cubic and hexagonal cell), liquid argon, liquid water; no `SYMMETRY`, `CUBIC`, `ORTHORHOMBIC`, `TETRAGONAL_AB` (hexagonal cell: `HEXAGONAL`); `VIRIAL` `XYZ`, `XY`, `Z`; two random seeds; no thermostat acts on the barostat.
- `extra/` (12): `CUBIC` and `ORTHORHOMBIC` with `VIRIAL XYZ` and a very slow barostat (5000 fs), CSVR on the barostat; these inputs finish today.

## Results: `table_all_cases.md`

| | current CP2K master | this pull request |
|---|---|---|
| motion breaks the symmetry (123 inputs) | 108 abort during the MD, 15 finish with a rise of the conserved energy of 0.5 to 75 meV/atom | 123 stop at the start with the message |
| motion keeps the symmetry (69 inputs) | 69 finish and conserve the energy | 69 finish, the energies of all printed steps are the same in every digit |

A run counts as conserving the energy if the conserved quantity changes by at most 1 meV/atom from the first to the last step. A change of up to 0.6 meV/atom is also seen without `SYMMETRY` when `VIRIAL` names one or two axes: the start velocities of the barostat along the other axes are removed in the first step. This is a different matter and is not changed here.

## Comparison with another cure (not part of the pull request)

`velocities_projected/` in every folder holds runs with a prototype (`cure_b_prototype.patch`) that removes the symmetry-breaking part of the cell velocities. With `VIRIAL XYZ` it conserves the energy for cubic, tetragonal, hexagonal and orthorhombic cells. Of the 123 inputs, 92 then conserve the energy, 11 finish with a larger change and 20 abort. It does not work for `RHOMBOHEDRAL` and `MONOCLINIC_GAMMA_AB`, does not respect `VIRIAL` when the two exclude each other (e.g. `CUBIC` with `VIRIAL Z`), blocks the shear that `MONOCLINIC` allows, does not cover `MSST`, and would need a new count of the independent velocities for the thermostat of the barostat.

## How to rerun

`run_one.sh <input folder> <version name> <cp2k.psmp>` runs one input with one process and keeps energies, cell, barostat velocities and messages; `make_table.py` writes the table; `make_inputs_all_combinations.py` writes the 96 inputs of `all_combinations/`.
Versions: CP2K commit 0537628521 (current_master) and the same with the pull request (stop_with_message) or the prototype (velocities_projected). Cluster account names and paths in the files are replaced by neutral ones.
One run of the current CP2K master (`all_combinations/symmetry_ORTHORHOMBIC/YZ`) was killed by the system because the exploding cell used up the memory; the later runs had a limit of 12 GB.
