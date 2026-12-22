#!/bin/bash
# packs inputs and outputs of all runs (no restart files) for this folder: collect_outputs.sh <run folder> > results.tgz
cd "$1" && tar cz --exclude=barostat_velocities.dat all_combinations cases extra table_all_cases.md run_one.sh
