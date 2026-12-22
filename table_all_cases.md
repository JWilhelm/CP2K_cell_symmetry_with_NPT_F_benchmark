Change of the conserved energy from the first to the last step in meV/atom (in brackets: its range over the run), or how the run ended.

| input | atoms | motion of the cell | current CP2K master | this pull request (stops with a message) | comparison: symmetry-breaking velocities removed |
|---|---|---|---|---|---|
| all_combinations/symmetry_CUBIC/MSST | 256 | symmetry broken by the motion | aborts after step 100 | stops at the start | aborts after step 100 |
| all_combinations/symmetry_CUBIC/X | 256 | symmetry broken by the motion | aborts after step 0 | stops at the start | -0.636 (0.636) |
| all_combinations/symmetry_CUBIC/XY | 256 | symmetry broken by the motion | aborts after step 0 | stops at the start | -0.642 (0.642) |
| all_combinations/symmetry_CUBIC/XYZ | 256 | symmetry broken by the motion | aborts after step 0 | stops at the start | +0.002 (0.003) |
| all_combinations/symmetry_CUBIC/XZ | 256 | symmetry broken by the motion | aborts after step 0 | stops at the start | -0.684 (0.684) |
| all_combinations/symmetry_CUBIC/Y | 256 | symmetry broken by the motion | aborts after step 0 | stops at the start | -0.606 (0.606) |
| all_combinations/symmetry_CUBIC/YZ | 256 | symmetry broken by the motion | aborts after step 0 | stops at the start | -0.622 (0.622) |
| all_combinations/symmetry_CUBIC/Z | 256 | symmetry broken by the motion | aborts after step 0 | stops at the start | -0.643 (0.643) |
| all_combinations/symmetry_HEXAGONAL_GAMMA_120/MSST | 441 | symmetry broken by the motion | aborts after step 50 | stops at the start | aborts after step 50 |
| all_combinations/symmetry_HEXAGONAL_GAMMA_120/X | 441 | symmetry broken by the motion | aborts after step 0 | stops at the start | -0.509 (0.509) |
| all_combinations/symmetry_HEXAGONAL_GAMMA_120/XY | 441 | symmetry broken by the motion | aborts after step 0 | stops at the start | +0.001 (0.002) |
| all_combinations/symmetry_HEXAGONAL_GAMMA_120/XYZ | 441 | symmetry broken by the motion | aborts after step 50 | stops at the start | +0.001 (0.002) |
| all_combinations/symmetry_HEXAGONAL_GAMMA_120/XZ | 441 | symmetry broken by the motion | aborts after step 50 | stops at the start | -0.417 (0.417) |
| all_combinations/symmetry_HEXAGONAL_GAMMA_120/Y | 441 | symmetry broken by the motion | aborts after step 0 | stops at the start | -0.497 (0.498) |
| all_combinations/symmetry_HEXAGONAL_GAMMA_120/YZ | 441 | symmetry broken by the motion | aborts after step 0 | stops at the start | -0.409 (0.409) |
| all_combinations/symmetry_HEXAGONAL_GAMMA_120/Z | 441 | symmetry kept by the motion | -0.033 (0.033) | -0.033 (0.033) | -0.001 (0.001) |
| all_combinations/symmetry_HEXAGONAL_GAMMA_60/MSST | 441 | symmetry broken by the motion | aborts after step 50 | stops at the start | aborts after step 50 |
| all_combinations/symmetry_HEXAGONAL_GAMMA_60/X | 441 | symmetry broken by the motion | aborts after step 0 | stops at the start | -0.540 (0.540) |
| all_combinations/symmetry_HEXAGONAL_GAMMA_60/XY | 441 | symmetry broken by the motion | aborts after step 0 | stops at the start | +0.002 (0.002) |
| all_combinations/symmetry_HEXAGONAL_GAMMA_60/XYZ | 441 | symmetry broken by the motion | aborts after step 0 | stops at the start | +0.001 (0.002) |
| all_combinations/symmetry_HEXAGONAL_GAMMA_60/XZ | 441 | symmetry broken by the motion | aborts after step 0 | stops at the start | -0.401 (0.401) |
| all_combinations/symmetry_HEXAGONAL_GAMMA_60/Y | 441 | symmetry broken by the motion | aborts after step 0 | stops at the start | -0.526 (0.526) |
| all_combinations/symmetry_HEXAGONAL_GAMMA_60/YZ | 441 | symmetry broken by the motion | aborts after step 0 | stops at the start | -0.381 (0.381) |
| all_combinations/symmetry_HEXAGONAL_GAMMA_60/Z | 441 | symmetry kept by the motion | -0.033 (0.033) | -0.033 (0.033) | -0.001 (0.001) |
| all_combinations/symmetry_MONOCLINIC/MSST | 256 | symmetry kept by the motion | +0.292 (0.335) | +0.292 (0.335) | +0.292 (0.335) |
| all_combinations/symmetry_MONOCLINIC/X | 256 | symmetry kept by the motion | -0.057 (0.058) | -0.057 (0.058) | -0.002 (0.003) |
| all_combinations/symmetry_MONOCLINIC/XY | 256 | symmetry broken by the motion | aborts after step 0 | stops at the start | +0.002 (0.002) |
| all_combinations/symmetry_MONOCLINIC/XYZ | 256 | symmetry broken by the motion | aborts after step 350 | stops at the start | +0.001 (0.003) |
| all_combinations/symmetry_MONOCLINIC/XZ | 256 | symmetry broken by the motion | +19.957 (20.442) | stops at the start | -0.000 (0.001) |
| all_combinations/symmetry_MONOCLINIC/Y | 256 | symmetry kept by the motion | -0.055 (0.057) | -0.055 (0.057) | +0.000 (0.002) |
| all_combinations/symmetry_MONOCLINIC/YZ | 256 | symmetry broken by the motion | aborts after step 150 | stops at the start | -0.000 (0.001) |
| all_combinations/symmetry_MONOCLINIC/Z | 256 | symmetry kept by the motion | -0.058 (0.058) | -0.058 (0.058) | -0.003 (0.003) |
| all_combinations/symmetry_MONOCLINIC_GAMMA_AB/MSST | 256 | symmetry broken by the motion | aborts after step 100 | stops at the start | aborts after step 100 |
| all_combinations/symmetry_MONOCLINIC_GAMMA_AB/X | 256 | symmetry broken by the motion | aborts after step 50 | stops at the start | aborts after step 50 |
| all_combinations/symmetry_MONOCLINIC_GAMMA_AB/XY | 256 | symmetry broken by the motion | aborts after step 100 | stops at the start | aborts after step 100 |
| all_combinations/symmetry_MONOCLINIC_GAMMA_AB/XYZ | 256 | symmetry broken by the motion | aborts after step 0 | stops at the start | aborts after step 200 |
| all_combinations/symmetry_MONOCLINIC_GAMMA_AB/XZ | 256 | symmetry broken by the motion | aborts after step 0 | stops at the start | aborts after step 2200 |
| all_combinations/symmetry_MONOCLINIC_GAMMA_AB/Y | 256 | symmetry broken by the motion | aborts after step 50 | stops at the start | aborts after step 50 |
| all_combinations/symmetry_MONOCLINIC_GAMMA_AB/YZ | 256 | symmetry broken by the motion | aborts after step 0 | stops at the start | aborts after step 1950 |
| all_combinations/symmetry_MONOCLINIC_GAMMA_AB/Z | 256 | symmetry kept by the motion | -0.057 (0.058) | -0.057 (0.058) | -0.002 (0.003) |
| all_combinations/symmetry_ORTHORHOMBIC/MSST | 256 | symmetry kept by the motion | +0.000 (0.004) | +0.000 (0.004) | +0.000 (0.004) |
| all_combinations/symmetry_ORTHORHOMBIC/X | 256 | symmetry kept by the motion | -0.057 (0.058) | -0.057 (0.058) | -0.002 (0.003) |
| all_combinations/symmetry_ORTHORHOMBIC/XY | 256 | symmetry broken by the motion | aborts after step 0 | stops at the start | +0.001 (0.002) |
| all_combinations/symmetry_ORTHORHOMBIC/XYZ | 256 | symmetry broken by the motion | aborts after step 0 | stops at the start | +0.001 (0.002) |
| all_combinations/symmetry_ORTHORHOMBIC/XZ | 256 | symmetry broken by the motion | aborts after step 0 | stops at the start | -0.001 (0.001) |
| all_combinations/symmetry_ORTHORHOMBIC/Y | 256 | symmetry kept by the motion | -0.055 (0.057) | -0.055 (0.057) | -0.000 (0.002) |
| all_combinations/symmetry_ORTHORHOMBIC/YZ | 256 | symmetry broken by the motion | aborts after step 50 | stops at the start | +0.001 (0.002) |
| all_combinations/symmetry_ORTHORHOMBIC/Z | 256 | symmetry kept by the motion | -0.058 (0.058) | -0.058 (0.058) | -0.002 (0.003) |
| all_combinations/symmetry_RHOMBOHEDRAL/MSST | 256 | symmetry broken by the motion | aborts after step 50 | stops at the start | aborts after step 50 |
| all_combinations/symmetry_RHOMBOHEDRAL/X | 256 | symmetry broken by the motion | aborts after step 0 | stops at the start | aborts after step 0 |
| all_combinations/symmetry_RHOMBOHEDRAL/XY | 256 | symmetry broken by the motion | aborts after step 0 | stops at the start | aborts after step 50 |
| all_combinations/symmetry_RHOMBOHEDRAL/XYZ | 256 | symmetry broken by the motion | aborts after step 0 | stops at the start | aborts after step 50 |
| all_combinations/symmetry_RHOMBOHEDRAL/XZ | 256 | symmetry broken by the motion | aborts after step 0 | stops at the start | aborts after step 0 |
| all_combinations/symmetry_RHOMBOHEDRAL/Y | 256 | symmetry broken by the motion | aborts after step 0 | stops at the start | aborts after step 0 |
| all_combinations/symmetry_RHOMBOHEDRAL/YZ | 256 | symmetry broken by the motion | aborts after step 0 | stops at the start | aborts after step 50 |
| all_combinations/symmetry_RHOMBOHEDRAL/Z | 256 | symmetry broken by the motion | aborts after step 0 | stops at the start | aborts after step 0 |
| all_combinations/symmetry_TETRAGONAL_AB/MSST | 256 | symmetry broken by the motion | aborts after step 100 | stops at the start | aborts after step 100 |
| all_combinations/symmetry_TETRAGONAL_AB/X | 256 | symmetry broken by the motion | aborts after step 0 | stops at the start | -0.611 (0.611) |
| all_combinations/symmetry_TETRAGONAL_AB/XY | 256 | symmetry broken by the motion | aborts after step 0 | stops at the start | +0.001 (0.001) |
| all_combinations/symmetry_TETRAGONAL_AB/XYZ | 256 | symmetry broken by the motion | aborts after step 0 | stops at the start | +0.001 (0.003) |
| all_combinations/symmetry_TETRAGONAL_AB/XZ | 256 | symmetry broken by the motion | aborts after step 0 | stops at the start | -0.303 (0.303) |
| all_combinations/symmetry_TETRAGONAL_AB/Y | 256 | symmetry broken by the motion | aborts after step 50 | stops at the start | -0.595 (0.595) |
| all_combinations/symmetry_TETRAGONAL_AB/YZ | 256 | symmetry broken by the motion | aborts after step 50 | stops at the start | -0.324 (0.324) |
| all_combinations/symmetry_TETRAGONAL_AB/Z | 256 | symmetry kept by the motion | -0.058 (0.059) | -0.058 (0.059) | -0.003 (0.004) |
| all_combinations/symmetry_TETRAGONAL_AC/MSST | 256 | symmetry broken by the motion | aborts after step 150 | stops at the start | aborts after step 150 |
| all_combinations/symmetry_TETRAGONAL_AC/X | 256 | symmetry broken by the motion | aborts after step 0 | stops at the start | -0.674 (0.674) |
| all_combinations/symmetry_TETRAGONAL_AC/XY | 256 | symmetry broken by the motion | aborts after step 0 | stops at the start | -0.405 (0.405) |
| all_combinations/symmetry_TETRAGONAL_AC/XYZ | 256 | symmetry broken by the motion | aborts after step 0 | stops at the start | +0.001 (0.002) |
| all_combinations/symmetry_TETRAGONAL_AC/XZ | 256 | symmetry broken by the motion | aborts after step 0 | stops at the start | -0.001 (0.002) |
| all_combinations/symmetry_TETRAGONAL_AC/Y | 256 | symmetry kept by the motion | -0.057 (0.057) | -0.057 (0.057) | +0.001 (0.002) |
| all_combinations/symmetry_TETRAGONAL_AC/YZ | 256 | symmetry broken by the motion | aborts after step 50 | stops at the start | -0.476 (0.476) |
| all_combinations/symmetry_TETRAGONAL_AC/Z | 256 | symmetry broken by the motion | aborts after step 50 | stops at the start | -0.702 (0.702) |
| all_combinations/symmetry_TETRAGONAL_BC/MSST | 256 | symmetry kept by the motion | +0.000 (1.680) | +0.000 (1.680) | +0.000 (1.680) |
| all_combinations/symmetry_TETRAGONAL_BC/X | 256 | symmetry kept by the motion | -0.057 (0.058) | -0.057 (0.058) | +0.001 (0.002) |
| all_combinations/symmetry_TETRAGONAL_BC/XY | 256 | symmetry broken by the motion | aborts after step 50 | stops at the start | -0.266 (0.266) |
| all_combinations/symmetry_TETRAGONAL_BC/XYZ | 256 | symmetry broken by the motion | aborts after step 0 | stops at the start | +0.002 (0.002) |
| all_combinations/symmetry_TETRAGONAL_BC/XZ | 256 | symmetry broken by the motion | aborts after step 0 | stops at the start | -0.296 (0.296) |
| all_combinations/symmetry_TETRAGONAL_BC/Y | 256 | symmetry broken by the motion | aborts after step 50 | stops at the start | -0.559 (0.559) |
| all_combinations/symmetry_TETRAGONAL_BC/YZ | 256 | symmetry broken by the motion | aborts after step 50 | stops at the start | +0.001 (0.001) |
| all_combinations/symmetry_TETRAGONAL_BC/Z | 256 | symmetry broken by the motion | aborts after step 50 | stops at the start | -0.589 (0.589) |
| all_combinations/symmetry_TRICLINIC/MSST | 256 | symmetry kept by the motion | +0.349 (0.394) | +0.349 (0.394) | +0.349 (0.394) |
| all_combinations/symmetry_TRICLINIC/X | 256 | symmetry kept by the motion | -0.056 (0.058) | -0.056 (0.058) | -0.056 (0.058) |
| all_combinations/symmetry_TRICLINIC/XY | 256 | symmetry kept by the motion | -0.021 (0.022) | -0.021 (0.022) | -0.021 (0.022) |
| all_combinations/symmetry_TRICLINIC/XYZ | 256 | symmetry kept by the motion | +0.003 (0.004) | +0.003 (0.004) | +0.003 (0.004) |
| all_combinations/symmetry_TRICLINIC/XZ | 256 | symmetry kept by the motion | -0.045 (0.047) | -0.045 (0.047) | -0.045 (0.047) |
| all_combinations/symmetry_TRICLINIC/Y | 256 | symmetry kept by the motion | -0.055 (0.056) | -0.055 (0.056) | -0.055 (0.056) |
| all_combinations/symmetry_TRICLINIC/YZ | 256 | symmetry kept by the motion | -0.043 (0.045) | -0.043 (0.045) | -0.043 (0.045) |
| all_combinations/symmetry_TRICLINIC/Z | 256 | symmetry kept by the motion | -0.058 (0.058) | -0.058 (0.058) | -0.058 (0.058) |
| all_combinations/symmetry_absent/MSST | 256 | symmetry kept by the motion | +0.000 (0.003) | +0.000 (0.003) | +0.000 (0.003) |
| all_combinations/symmetry_absent/X | 256 | symmetry kept by the motion | -0.058 (0.058) | -0.058 (0.058) | -0.058 (0.058) |
| all_combinations/symmetry_absent/XY | 256 | symmetry kept by the motion | -0.022 (0.022) | -0.022 (0.022) | -0.022 (0.022) |
| all_combinations/symmetry_absent/XYZ | 256 | symmetry kept by the motion | +0.002 (0.003) | +0.002 (0.003) | +0.002 (0.003) |
| all_combinations/symmetry_absent/XZ | 256 | symmetry kept by the motion | -0.045 (0.046) | -0.045 (0.046) | -0.045 (0.046) |
| all_combinations/symmetry_absent/Y | 256 | symmetry kept by the motion | -0.056 (0.057) | -0.056 (0.057) | -0.056 (0.057) |
| all_combinations/symmetry_absent/YZ | 256 | symmetry kept by the motion | -0.044 (0.045) | -0.044 (0.045) | -0.044 (0.045) |
| all_combinations/symmetry_absent/Z | 256 | symmetry kept by the motion | -0.058 (0.059) | -0.058 (0.059) | -0.058 (0.059) |
| cases/argon_liquid/symmetry_CUBIC/npt_f_barostat_thermostat_off/virial_XYZ_seed_1 | 256 | symmetry broken by the motion | aborts after step 0 | stops at the start | -0.007 (0.008) |
| cases/argon_liquid/symmetry_CUBIC/npt_f_barostat_thermostat_off/virial_XYZ_seed_2 | 256 | symmetry broken by the motion | aborts after step 0 | stops at the start | +0.001 (0.004) |
| cases/argon_liquid/symmetry_CUBIC/npt_f_barostat_thermostat_off/virial_XY_seed_1 | 256 | symmetry broken by the motion | aborts after step 50 | stops at the start | -12.923 (12.923) |
| cases/argon_liquid/symmetry_CUBIC/npt_f_barostat_thermostat_off/virial_XY_seed_2 | 256 | symmetry broken by the motion | aborts after step 50 | stops at the start | -12.585 (12.585) |
| cases/argon_liquid/symmetry_CUBIC/npt_f_barostat_thermostat_off/virial_Z_seed_1 | 256 | symmetry broken by the motion | aborts after step 50 | stops at the start | -4.381 (4.381) |
| cases/argon_liquid/symmetry_CUBIC/npt_f_barostat_thermostat_off/virial_Z_seed_2 | 256 | symmetry broken by the motion | aborts after step 50 | stops at the start | -4.582 (4.587) |
| cases/argon_liquid/symmetry_ORTHORHOMBIC/npt_f_barostat_thermostat_off/virial_XYZ_seed_1 | 256 | symmetry broken by the motion | aborts after step 50 | stops at the start | -0.003 (0.004) |
| cases/argon_liquid/symmetry_ORTHORHOMBIC/npt_f_barostat_thermostat_off/virial_XYZ_seed_2 | 256 | symmetry broken by the motion | aborts after step 100 | stops at the start | -0.003 (0.005) |
| cases/argon_liquid/symmetry_ORTHORHOMBIC/npt_f_barostat_thermostat_off/virial_XY_seed_1 | 256 | symmetry broken by the motion | aborts after step 150 | stops at the start | -0.002 (0.012) |
| cases/argon_liquid/symmetry_ORTHORHOMBIC/npt_f_barostat_thermostat_off/virial_XY_seed_2 | 256 | symmetry broken by the motion | aborts after step 150 | stops at the start | -0.019 (0.026) |
| cases/argon_liquid/symmetry_ORTHORHOMBIC/npt_f_barostat_thermostat_off/virial_Z_seed_1 | 256 | symmetry kept by the motion | -0.147 (0.159) | -0.147 (0.159) | -0.010 (0.021) |
| cases/argon_liquid/symmetry_ORTHORHOMBIC/npt_f_barostat_thermostat_off/virial_Z_seed_2 | 256 | symmetry kept by the motion | -0.126 (0.139) | -0.126 (0.139) | -0.089 (0.099) |
| cases/argon_liquid/symmetry_TETRAGONAL_AB/npt_f_barostat_thermostat_off/virial_XYZ_seed_1 | 256 | symmetry broken by the motion | aborts after step 0 | stops at the start | -0.003 (0.005) |
| cases/argon_liquid/symmetry_TETRAGONAL_AB/npt_f_barostat_thermostat_off/virial_XYZ_seed_2 | 256 | symmetry broken by the motion | aborts after step 0 | stops at the start | +0.001 (0.004) |
| cases/argon_liquid/symmetry_TETRAGONAL_AB/npt_f_barostat_thermostat_off/virial_XY_seed_1 | 256 | symmetry broken by the motion | aborts after step 100 | stops at the start | -0.004 (0.013) |
| cases/argon_liquid/symmetry_TETRAGONAL_AB/npt_f_barostat_thermostat_off/virial_XY_seed_2 | 256 | symmetry broken by the motion | aborts after step 150 | stops at the start | -0.021 (0.027) |
| cases/argon_liquid/symmetry_TETRAGONAL_AB/npt_f_barostat_thermostat_off/virial_Z_seed_1 | 256 | symmetry kept by the motion | -0.149 (0.159) | -0.149 (0.159) | -0.010 (0.021) |
| cases/argon_liquid/symmetry_TETRAGONAL_AB/npt_f_barostat_thermostat_off/virial_Z_seed_2 | 256 | symmetry kept by the motion | -0.126 (0.139) | -0.126 (0.139) | -0.073 (0.084) |
| cases/argon_liquid/symmetry_absent/npt_f_barostat_thermostat_off/virial_XYZ_seed_1 | 256 | symmetry kept by the motion | -0.005 (0.007) | -0.005 (0.007) | -0.005 (0.007) |
| cases/argon_liquid/symmetry_absent/npt_f_barostat_thermostat_off/virial_XYZ_seed_2 | 256 | symmetry kept by the motion | -0.003 (0.006) | -0.003 (0.006) | -0.003 (0.006) |
| cases/argon_liquid/symmetry_absent/npt_f_barostat_thermostat_off/virial_XY_seed_1 | 256 | symmetry kept by the motion | -0.057 (0.065) | -0.057 (0.065) | -0.057 (0.065) |
| cases/argon_liquid/symmetry_absent/npt_f_barostat_thermostat_off/virial_XY_seed_2 | 256 | symmetry kept by the motion | -0.056 (0.063) | -0.056 (0.063) | -0.056 (0.063) |
| cases/argon_liquid/symmetry_absent/npt_f_barostat_thermostat_off/virial_Z_seed_1 | 256 | symmetry kept by the motion | -0.146 (0.159) | -0.146 (0.159) | -0.146 (0.159) |
| cases/argon_liquid/symmetry_absent/npt_f_barostat_thermostat_off/virial_Z_seed_2 | 256 | symmetry kept by the motion | -0.124 (0.139) | -0.124 (0.139) | -0.124 (0.139) |
| cases/argon_solid/symmetry_CUBIC/npt_f_barostat_thermostat_off/virial_XYZ_seed_1 | 256 | symmetry broken by the motion | aborts after step 0 | stops at the start | +0.003 (0.004) |
| cases/argon_solid/symmetry_CUBIC/npt_f_barostat_thermostat_off/virial_XYZ_seed_2 | 256 | symmetry broken by the motion | aborts after step 0 | stops at the start | +0.001 (0.004) |
| cases/argon_solid/symmetry_CUBIC/npt_f_barostat_thermostat_off/virial_XY_seed_1 | 256 | symmetry broken by the motion | aborts after step 0 | stops at the start | -6.052 (6.052) |
| cases/argon_solid/symmetry_CUBIC/npt_f_barostat_thermostat_off/virial_XY_seed_2 | 256 | symmetry broken by the motion | aborts after step 0 | stops at the start | -6.294 (6.294) |
| cases/argon_solid/symmetry_CUBIC/npt_f_barostat_thermostat_off/virial_Z_seed_1 | 256 | symmetry broken by the motion | aborts after step 0 | stops at the start | -3.603 (3.603) |
| cases/argon_solid/symmetry_CUBIC/npt_f_barostat_thermostat_off/virial_Z_seed_2 | 256 | symmetry broken by the motion | aborts after step 0 | stops at the start | -3.491 (3.491) |
| cases/argon_solid/symmetry_ORTHORHOMBIC/npt_f_barostat_thermostat_off/virial_XYZ_seed_1 | 256 | symmetry broken by the motion | aborts after step 0 | stops at the start | +0.004 (0.006) |
| cases/argon_solid/symmetry_ORTHORHOMBIC/npt_f_barostat_thermostat_off/virial_XYZ_seed_2 | 256 | symmetry broken by the motion | aborts after step 50 | stops at the start | -0.004 (0.008) |
| cases/argon_solid/symmetry_ORTHORHOMBIC/npt_f_barostat_thermostat_off/virial_XY_seed_1 | 256 | symmetry broken by the motion | aborts after step 0 | stops at the start | -0.001 (0.003) |
| cases/argon_solid/symmetry_ORTHORHOMBIC/npt_f_barostat_thermostat_off/virial_XY_seed_2 | 256 | symmetry broken by the motion | aborts after step 50 | stops at the start | -0.007 (0.011) |
| cases/argon_solid/symmetry_ORTHORHOMBIC/npt_f_barostat_thermostat_off/virial_Z_seed_1 | 256 | symmetry kept by the motion | -0.057 (0.059) | -0.057 (0.059) | -0.002 (0.004) |
| cases/argon_solid/symmetry_ORTHORHOMBIC/npt_f_barostat_thermostat_off/virial_Z_seed_2 | 256 | symmetry kept by the motion | -0.048 (0.051) | -0.048 (0.051) | -0.033 (0.035) |
| cases/argon_solid/symmetry_TETRAGONAL_AB/npt_f_barostat_thermostat_off/virial_XYZ_seed_1 | 256 | symmetry broken by the motion | aborts after step 0 | stops at the start | +0.001 (0.004) |
| cases/argon_solid/symmetry_TETRAGONAL_AB/npt_f_barostat_thermostat_off/virial_XYZ_seed_2 | 256 | symmetry broken by the motion | aborts after step 0 | stops at the start | +0.006 (0.007) |
| cases/argon_solid/symmetry_TETRAGONAL_AB/npt_f_barostat_thermostat_off/virial_XY_seed_1 | 256 | symmetry broken by the motion | aborts after step 0 | stops at the start | -0.004 (0.007) |
| cases/argon_solid/symmetry_TETRAGONAL_AB/npt_f_barostat_thermostat_off/virial_XY_seed_2 | 256 | symmetry broken by the motion | aborts after step 50 | stops at the start | -0.010 (0.011) |
| cases/argon_solid/symmetry_TETRAGONAL_AB/npt_f_barostat_thermostat_off/virial_Z_seed_1 | 256 | symmetry kept by the motion | -0.057 (0.059) | -0.057 (0.059) | -0.002 (0.004) |
| cases/argon_solid/symmetry_TETRAGONAL_AB/npt_f_barostat_thermostat_off/virial_Z_seed_2 | 256 | symmetry kept by the motion | -0.048 (0.051) | -0.048 (0.051) | -0.029 (0.030) |
| cases/argon_solid/symmetry_absent/npt_f_barostat_thermostat_off/virial_XYZ_seed_1 | 256 | symmetry kept by the motion | +0.003 (0.008) | +0.003 (0.008) | +0.003 (0.008) |
| cases/argon_solid/symmetry_absent/npt_f_barostat_thermostat_off/virial_XYZ_seed_2 | 256 | symmetry kept by the motion | -0.001 (0.006) | -0.001 (0.006) | -0.001 (0.006) |
| cases/argon_solid/symmetry_absent/npt_f_barostat_thermostat_off/virial_XY_seed_1 | 256 | symmetry kept by the motion | -0.021 (0.022) | -0.021 (0.022) | -0.021 (0.022) |
| cases/argon_solid/symmetry_absent/npt_f_barostat_thermostat_off/virial_XY_seed_2 | 256 | symmetry kept by the motion | -0.022 (0.025) | -0.022 (0.025) | -0.022 (0.025) |
| cases/argon_solid/symmetry_absent/npt_f_barostat_thermostat_off/virial_Z_seed_1 | 256 | symmetry kept by the motion | -0.057 (0.059) | -0.057 (0.059) | -0.057 (0.059) |
| cases/argon_solid/symmetry_absent/npt_f_barostat_thermostat_off/virial_Z_seed_2 | 256 | symmetry kept by the motion | -0.048 (0.051) | -0.048 (0.051) | -0.048 (0.051) |
| cases/argon_solid_hexagonal/symmetry_HEXAGONAL/npt_f_barostat_thermostat_off/virial_XYZ_seed_1 | 441 | symmetry broken by the motion | aborts after step 0 | stops at the start | -0.001 (0.003) |
| cases/argon_solid_hexagonal/symmetry_HEXAGONAL/npt_f_barostat_thermostat_off/virial_XYZ_seed_2 | 441 | symmetry broken by the motion | aborts after step 0 | stops at the start | +0.001 (0.003) |
| cases/argon_solid_hexagonal/symmetry_HEXAGONAL/npt_f_barostat_thermostat_off/virial_XY_seed_1 | 441 | symmetry broken by the motion | aborts after step 0 | stops at the start | -0.001 (0.003) |
| cases/argon_solid_hexagonal/symmetry_HEXAGONAL/npt_f_barostat_thermostat_off/virial_XY_seed_2 | 441 | symmetry broken by the motion | aborts after step 0 | stops at the start | -0.001 (0.005) |
| cases/argon_solid_hexagonal/symmetry_HEXAGONAL/npt_f_barostat_thermostat_off/virial_Z_seed_1 | 441 | symmetry kept by the motion | -0.032 (0.034) | -0.032 (0.034) | -0.001 (0.003) |
| cases/argon_solid_hexagonal/symmetry_HEXAGONAL/npt_f_barostat_thermostat_off/virial_Z_seed_2 | 441 | symmetry kept by the motion | -0.028 (0.030) | -0.028 (0.030) | -0.011 (0.016) |
| cases/argon_solid_hexagonal/symmetry_absent/npt_f_barostat_thermostat_off/virial_XYZ_seed_1 | 441 | symmetry kept by the motion | +0.001 (0.003) | +0.001 (0.003) | +0.001 (0.003) |
| cases/argon_solid_hexagonal/symmetry_absent/npt_f_barostat_thermostat_off/virial_XYZ_seed_2 | 441 | symmetry kept by the motion | +0.004 (0.005) | +0.004 (0.005) | +0.004 (0.005) |
| cases/argon_solid_hexagonal/symmetry_absent/npt_f_barostat_thermostat_off/virial_XY_seed_1 | 441 | symmetry kept by the motion | -0.012 (0.014) | -0.012 (0.014) | -0.012 (0.014) |
| cases/argon_solid_hexagonal/symmetry_absent/npt_f_barostat_thermostat_off/virial_XY_seed_2 | 441 | symmetry kept by the motion | -0.014 (0.015) | -0.014 (0.015) | -0.014 (0.015) |
| cases/argon_solid_hexagonal/symmetry_absent/npt_f_barostat_thermostat_off/virial_Z_seed_1 | 441 | symmetry kept by the motion | -0.035 (0.035) | -0.035 (0.035) | -0.035 (0.035) |
| cases/argon_solid_hexagonal/symmetry_absent/npt_f_barostat_thermostat_off/virial_Z_seed_2 | 441 | symmetry kept by the motion | -0.029 (0.031) | -0.029 (0.031) | -0.029 (0.031) |
| cases/water_liquid/symmetry_CUBIC/npt_f_barostat_thermostat_off/virial_XYZ_seed_1 | 192 | symmetry broken by the motion | aborts after step 1400 | stops at the start | +0.025 (0.185) |
| cases/water_liquid/symmetry_CUBIC/npt_f_barostat_thermostat_off/virial_XYZ_seed_2 | 192 | symmetry broken by the motion | aborts after step 1100 | stops at the start | +0.028 (0.156) |
| cases/water_liquid/symmetry_CUBIC/npt_f_barostat_thermostat_off/virial_XY_seed_1 | 192 | symmetry broken by the motion | aborts after step 5150 | stops at the start | -3.727 (3.738) |
| cases/water_liquid/symmetry_CUBIC/npt_f_barostat_thermostat_off/virial_XY_seed_2 | 192 | symmetry broken by the motion | aborts after step 2450 | stops at the start | -2.774 (2.786) |
| cases/water_liquid/symmetry_CUBIC/npt_f_barostat_thermostat_off/virial_Z_seed_1 | 192 | symmetry broken by the motion | +70.438 (70.616) | stops at the start | -1.144 (1.174) |
| cases/water_liquid/symmetry_CUBIC/npt_f_barostat_thermostat_off/virial_Z_seed_2 | 192 | symmetry broken by the motion | +74.658 (76.146) | stops at the start | -0.918 (0.949) |
| cases/water_liquid/symmetry_ORTHORHOMBIC/npt_f_barostat_thermostat_off/virial_XYZ_seed_1 | 192 | symmetry broken by the motion | aborts after step 4950 | stops at the start | +0.079 (0.155) |
| cases/water_liquid/symmetry_ORTHORHOMBIC/npt_f_barostat_thermostat_off/virial_XYZ_seed_2 | 192 | symmetry broken by the motion | aborts after step 8050 | stops at the start | +0.017 (0.164) |
| cases/water_liquid/symmetry_ORTHORHOMBIC/npt_f_barostat_thermostat_off/virial_XY_seed_1 | 192 | symmetry broken by the motion | aborts after step 14650 | stops at the start | +0.024 (0.164) |
| cases/water_liquid/symmetry_ORTHORHOMBIC/npt_f_barostat_thermostat_off/virial_XY_seed_2 | 192 | symmetry broken by the motion | aborts after step 12850 | stops at the start | -0.039 (0.145) |
| cases/water_liquid/symmetry_ORTHORHOMBIC/npt_f_barostat_thermostat_off/virial_Z_seed_1 | 192 | symmetry kept by the motion | -0.509 (0.620) | -0.509 (0.620) | -0.071 (0.200) |
| cases/water_liquid/symmetry_ORTHORHOMBIC/npt_f_barostat_thermostat_off/virial_Z_seed_2 | 192 | symmetry kept by the motion | -0.449 (0.544) | -0.449 (0.544) | -0.294 (0.384) |
| cases/water_liquid/symmetry_TETRAGONAL_AB/npt_f_barostat_thermostat_off/virial_XYZ_seed_1 | 192 | symmetry broken by the motion | aborts after step 2350 | stops at the start | +0.039 (0.191) |
| cases/water_liquid/symmetry_TETRAGONAL_AB/npt_f_barostat_thermostat_off/virial_XYZ_seed_2 | 192 | symmetry broken by the motion | aborts after step 1750 | stops at the start | +0.042 (0.135) |
| cases/water_liquid/symmetry_TETRAGONAL_AB/npt_f_barostat_thermostat_off/virial_XY_seed_1 | 192 | symmetry broken by the motion | aborts after step 13200 | stops at the start | +0.045 (0.152) |
| cases/water_liquid/symmetry_TETRAGONAL_AB/npt_f_barostat_thermostat_off/virial_XY_seed_2 | 192 | symmetry broken by the motion | aborts after step 4600 | stops at the start | -0.064 (0.170) |
| cases/water_liquid/symmetry_TETRAGONAL_AB/npt_f_barostat_thermostat_off/virial_Z_seed_1 | 192 | symmetry kept by the motion | -0.579 (0.647) | -0.579 (0.647) | -0.042 (0.194) |
| cases/water_liquid/symmetry_TETRAGONAL_AB/npt_f_barostat_thermostat_off/virial_Z_seed_2 | 192 | symmetry kept by the motion | -0.450 (0.530) | -0.450 (0.530) | -0.272 (0.348) |
| cases/water_liquid/symmetry_absent/npt_f_barostat_thermostat_off/virial_XYZ_seed_1 | 192 | symmetry kept by the motion | +0.082 (0.139) | +0.082 (0.139) | +0.082 (0.139) |
| cases/water_liquid/symmetry_absent/npt_f_barostat_thermostat_off/virial_XYZ_seed_2 | 192 | symmetry kept by the motion | +0.034 (0.134) | +0.034 (0.134) | +0.034 (0.134) |
| cases/water_liquid/symmetry_absent/npt_f_barostat_thermostat_off/virial_XY_seed_1 | 192 | symmetry kept by the motion | -0.128 (0.243) | -0.128 (0.243) | -0.128 (0.243) |
| cases/water_liquid/symmetry_absent/npt_f_barostat_thermostat_off/virial_XY_seed_2 | 192 | symmetry kept by the motion | -0.207 (0.311) | -0.207 (0.311) | -0.207 (0.311) |
| cases/water_liquid/symmetry_absent/npt_f_barostat_thermostat_off/virial_Z_seed_1 | 192 | symmetry kept by the motion | -0.592 (0.627) | -0.592 (0.627) | -0.592 (0.627) |
| cases/water_liquid/symmetry_absent/npt_f_barostat_thermostat_off/virial_Z_seed_2 | 192 | symmetry kept by the motion | -0.518 (0.552) | -0.518 (0.552) | -0.518 (0.552) |
| extra/argon_liquid/symmetry_CUBIC/npt_f_csvr_barostat_timecon_5000/virial_XYZ_seed_1 | 256 | symmetry broken by the motion | +44.096 (44.096) | stops at the start | -0.002 (0.012) |
| extra/argon_liquid/symmetry_CUBIC/npt_f_csvr_barostat_timecon_5000/virial_XYZ_seed_2 | 256 | symmetry broken by the motion | +47.577 (47.577) | stops at the start | -0.001 (0.011) |
| extra/argon_liquid/symmetry_ORTHORHOMBIC/npt_f_csvr_barostat_timecon_5000/virial_XYZ_seed_1 | 256 | symmetry broken by the motion | +32.686 (32.686) | stops at the start | -0.003 (0.007) |
| extra/argon_liquid/symmetry_ORTHORHOMBIC/npt_f_csvr_barostat_timecon_5000/virial_XYZ_seed_2 | 256 | symmetry broken by the motion | +35.968 (35.969) | stops at the start | -0.001 (0.004) |
| extra/argon_solid/symmetry_CUBIC/npt_f_csvr_barostat_timecon_5000/virial_XYZ_seed_1 | 256 | symmetry broken by the motion | +38.304 (38.304) | stops at the start | -0.015 (0.020) |
| extra/argon_solid/symmetry_CUBIC/npt_f_csvr_barostat_timecon_5000/virial_XYZ_seed_2 | 256 | symmetry broken by the motion | +38.168 (38.168) | stops at the start | -0.014 (0.019) |
| extra/argon_solid/symmetry_ORTHORHOMBIC/npt_f_csvr_barostat_timecon_5000/virial_XYZ_seed_1 | 256 | symmetry broken by the motion | +29.215 (29.298) | stops at the start | +0.003 (0.005) |
| extra/argon_solid/symmetry_ORTHORHOMBIC/npt_f_csvr_barostat_timecon_5000/virial_XYZ_seed_2 | 256 | symmetry broken by the motion | +29.350 (29.441) | stops at the start | +0.001 (0.004) |
| extra/water_liquid/symmetry_CUBIC/npt_f_csvr_barostat_timecon_5000/virial_XYZ_seed_1 | 192 | symmetry broken by the motion | +1.193 (1.889) | stops at the start | -0.078 (0.256) |
| extra/water_liquid/symmetry_CUBIC/npt_f_csvr_barostat_timecon_5000/virial_XYZ_seed_2 | 192 | symmetry broken by the motion | +2.686 (2.722) | stops at the start | -0.226 (0.398) |
| extra/water_liquid/symmetry_ORTHORHOMBIC/npt_f_csvr_barostat_timecon_5000/virial_XYZ_seed_1 | 192 | symmetry broken by the motion | +1.127 (1.636) | stops at the start | +0.008 (0.166) |
| extra/water_liquid/symmetry_ORTHORHOMBIC/npt_f_csvr_barostat_timecon_5000/virial_XYZ_seed_2 | 192 | symmetry broken by the motion | +0.537 (1.173) | stops at the start | +0.037 (0.163) |

## Counts

| motion of the cell | version | inputs | stop at the start | abort later | finish, change up to 1.0 meV/atom | finish, larger change | not run |
|---|---|---|---|---|---|---|---|
| symmetry broken by the motion | current_master | 123 | 0 | 108 | 1 | 14 | 0 |
| symmetry broken by the motion | stop_with_message | 123 | 123 | 0 | 0 | 0 | 0 |
| symmetry broken by the motion | velocities_projected | 123 | 0 | 20 | 92 | 11 | 0 |
| symmetry kept by the motion | current_master | 69 | 0 | 0 | 69 | 0 | 0 |
| symmetry kept by the motion | stop_with_message | 69 | 0 | 0 | 69 | 0 | 0 |
| symmetry kept by the motion | velocities_projected | 69 | 0 | 0 | 69 | 0 | 0 |

Motion that keeps the symmetry, this pull request against the current CP2K master: the energies of all printed steps agree in every digit in 69 of 69 runs. Not identical: none.
