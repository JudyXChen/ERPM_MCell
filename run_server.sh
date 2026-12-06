#!/usr/bin/env bash
# Long (2 s) MCell run on a Linux server, detached from the SSH session.
#
#   PY=/path/to/python3 MCELL_PATH=/path/to/mcell ./run_server.sh [NAME] [N_SEEDS] [PARALLEL]
#
#   NAME      run directory runs/NAME           (default 2s_<date-time>)
#   N_SEEDS   seeds 1..N                         (default 4)
#   PARALLEL  seeds at the same time (cores)     (default = N_SEEDS)
#   PY        Python that can `import mcell` (MCell 4: python3 with MCELL_PATH/lib on its path)
#   MCELL_PATH  MCell 4 folder that contains lib/mcell.so
#
# Each seed simulates 2 s (1e-7 s steps) and is stopped at 50 ms if no RyR has opened by then
# (no ER release, so nothing to recover from; see soce.py). Seeds with an opening keep running;
# expect ~6-7 min wall time per simulated ms per seed (~5 h to the 50 ms check, ~9 days for 2 s).
#
# Watch:   tail -f runs/NAME/logs/seed_1.log        (progress line every 10 ms simulated)
#          cat runs/NAME/run_info.txt              (per-seed status when done)
# Stop one seed and keep its data:  touch runs/NAME/STOP_<seed>     (all seeds: touch runs/NAME/STOP)
# Plot (any machine with the erpm env and ../ERPM):  python tools/plot_run.py runs/NAME --smooth-ms 0.2
set -euo pipefail
cd "$(dirname "$0")"
NAME=${1:-2s_$(date +%Y%m%d-%H%M)}
N=${2:-4}
J=${3:-$N}
: "${PY:?set PY to the Python that can import mcell}"
: "${MCELL_PATH:?set MCELL_PATH to the MCell 4 folder with lib/mcell.so}"
export PY MCELL_PATH
mkdir -p runs
nohup setsid ./run_seeds.sh -n "$N" -j "$J" -t 2000 -c 50 -o "$NAME" -P > "runs/$NAME.launcher.log" 2>&1 < /dev/null &
echo "started runs/$NAME (pid $!); launcher output: runs/$NAME.launcher.log"
