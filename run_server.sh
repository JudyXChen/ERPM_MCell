#!/usr/bin/env bash
# Long (2 s) MCell run on a Linux server, detached from the SSH session (in tmux if installed, else nohup).
#
#   ./run_server.sh [NAME] [N_SEEDS] [PARALLEL] [SCENE]
#
# One-time setup on the server: create mcell_paths.env in this folder (gitignored), e.g.
#   export PY=/home/me/Blender-4.4.3-CellBlender/4.4/python/bin/python3.11
#   export MCELL_PATH=/home/me/Blender-4.4.3-CellBlender/4.4/extensions/system/cellblender/extensions/mcell
#
#   NAME      run directory runs/NAME           (default 2s_<date-time>)
#   N_SEEDS   seeds 1..N                         (default 4)
#   PARALLEL  seeds at the same time (cores)     (default = N_SEEDS)
#   SCENE     the scene .blend (run_seeds.sh -m) (default model/ideal_geom/tube_ER/soce_on.blend)
#   PY          Python that can `import mcell` (from mcell_paths.env or the environment)
#   MCELL_PATH  MCell 4 folder that contains lib/mcell.so
#
# Each seed simulates 2 s (1e-7 s steps) and is stopped at 50 ms if no RyR has opened by then
# (no ER release, so nothing to recover from; see soce.py). Seeds with an opening keep running;
# expect ~6-7 min wall time per simulated ms per seed (~5 h to the 50 ms check, ~9 days for 2 s).
#
# Watch:   tmux attach -t NAME   (live launcher output; detach again with Ctrl-b d; list sessions: tmux ls)
#          tail -f runs/NAME/logs/seed_1.log        (progress line every 10 ms simulated)
#          cat runs/NAME/run_info.txt              (per-seed status when done)
# Stop one seed and keep its data:  touch runs/NAME/STOP_<seed>     (all seeds: touch runs/NAME/STOP)
# SOCE off (control):  ./run_server.sh NAME 4 4 model/ideal_geom/tube_ER/soce_off.blend
# MCELL_* settings (e.g. MCELL_SNAP_MS=0 ./run_server.sh NAME) are forwarded to run_seeds.sh.
# Plot (any machine with the erpm env and ../ERPM):  python tools/plot_run.py runs/NAME --smooth-ms 0.2
set -euo pipefail
cd "$(dirname "$0")"
[[ -f mcell_paths.env ]] && source mcell_paths.env
NAME=${1:-2s_$(date +%Y%m%d-%H%M)}
N=${2:-4}
J=${3:-$N}
SCENE=${4:-model/ideal_geom/tube_ER/soce_on.blend}
: "${PY:?set PY in mcell_paths.env (see header)}"
: "${MCELL_PATH:?set MCELL_PATH in mcell_paths.env (see header)}"
export PY MCELL_PATH
mkdir -p runs
# Forward MCELL_* settings explicitly: a tmux server that is already running does not inherit
# this shell's environment (e.g.  MCELL_SNAP_MS=0 ./run_server.sh NAME).
FWD=$(env | grep '^MCELL_' | grep -v '^MCELL_PATH=' | sed "s/=\(.*\)/='\1'/" | tr '\n' ' ' || true)
CMD="env $FWD./run_seeds.sh -m $SCENE -n $N -j $J -t 2000 -c 50 -o $NAME -P 2>&1 | tee runs/$NAME.launcher.log"
if command -v tmux >/dev/null; then
    SESSION=${NAME//[.:]/_}                       # tmux session names cannot contain . or :
    tmux new-session -d -s "$SESSION" "$CMD; echo; echo 'run finished; press Enter to close'; read"
    echo "started runs/$NAME in tmux session '$SESSION': attach with  tmux attach -t $SESSION  (detach: Ctrl-b d)"
else
    nohup setsid bash -c "$CMD" > /dev/null 2>&1 < /dev/null &
    echo "started runs/$NAME (pid $!, no tmux: nohup); launcher output: runs/$NAME.launcher.log"
fi
