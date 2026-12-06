#!/usr/bin/env bash
# Run the model for several seeds into runs/<name>/, then plot the seed-averaged result.
#
# Usage:
#   ./run_seeds.sh [-n N_SEEDS | -s "SEED SEED ..."] [-t SIM_MS] [-j PARALLEL] [-o NAME] [-d TIME_STEP] [-P]
#
#   -n N         run seeds 1..N                                   (default: 1 seed, seed 1)
#   -s "1 5 9"   run exactly these seeds (overrides -n)
#   -t MS        simulated time in ms                             (default: 35)
#   -j J         seeds run at the same time, one CPU core each    (default: 1)
#   -o NAME      run directory runs/NAME                          (default: <MS>ms_<n>seeds_<date-time>)
#   -d DT        MCell time step in s                             (default: 1e-7; do not go coarser)
#   -P           skip plotting
#
# The model files are copied into runs/NAME first and each seed runs from that copy, so editing the
# model while a run is going does not change it. When all seeds are done, every copied file that git
# already has is removed again and listed in runs/NAME/model_files.txt (tools/runfiles.py); files with
# uncommitted edits stay. Rebuild the full copy with: python3 tools/runfiles.py restore runs/NAME.
# Per seed: runs/NAME/react_data/seed_0000N/ (counts), runs/NAME/logs/seed_N.log. Plots (mean over the finished seeds): runs/NAME/results/.
#
# SOCE switches are read from the environment and passed through (see soce.py):
#   MCELL_SOCE=0                 Orai stay closed (default 1 = on)
#   MCELL_SOCE_SENSE=global      STIM reads whole-ER Ca (default local)
#   MCELL_SOCE_DT=1e-3           STIM sensing window, s (default 1e-3)
#
# Wall time: about 7 min per simulated ms per seed at 1e-7 s on an M-series core (35 ms ~ 4 h).
# The voltage tables in parameters.py end at 300 ms (rates hold their last value after that);
# for longer runs regenerate them: python tools/make_voltage_tables.py --end <s>.
set -euo pipefail
cd "$(dirname "$0")"
ROOT=$(pwd)

BLENDER_RES=/Applications/Blender-4.4.3-CellBlender/blender.app/Contents/Resources/4.4
export MCELL_PATH="${MCELL_PATH:-$BLENDER_RES/extensions/system/cellblender/extensions/mcell}"
PY="${PY:-$BLENDER_RES/python/bin/python3.11}"          # Python that can import mcell
CONDA_ENV="${CONDA_ENV:-erpm}"                         # env with matplotlib + ../ERPM for plotting

N=1; SEEDS=""; T_MS=35; J=1; NAME=""; DT=1e-7; PLOT=1
while getopts "n:s:t:j:o:d:Ph" opt; do
    case $opt in
        n) N=$OPTARG ;; s) SEEDS=$OPTARG ;; t) T_MS=$OPTARG ;; j) J=$OPTARG ;;
        o) NAME=$OPTARG ;; d) DT=$OPTARG ;; P) PLOT=0 ;;
        *) sed -n '2,28p' "$0"; exit 1 ;;
    esac
done
[[ -z "$SEEDS" ]] && SEEDS=$(seq -s " " 1 "$N")
NSEEDS=$(echo $SEEDS | wc -w | tr -d ' ')
ITER=$(python3 -c "print(round($T_MS * 1e-3 / $DT))")
NAME=${NAME:-${T_MS}ms_${NSEEDS}seeds_$(date +%Y%m%d-%H%M)}
RUN=$ROOT/runs/$NAME

[[ -x "$PY" ]] || { echo "MCell Python not found: $PY (set PY=...)" >&2; exit 1; }
[[ -d "$MCELL_PATH/lib" ]] || { echo "MCELL_PATH has no lib/: $MCELL_PATH" >&2; exit 1; }
python3 -c "import sys; sys.exit($T_MS > 300)" || echo "WARNING: $T_MS ms > 300 ms voltage tables (see header)" >&2

mkdir -p "$RUN/logs"
rsync -a --exclude runs --exclude .git --exclude doc --exclude tools --exclude __pycache__ --exclude react_data --exclude viz_data \
      --exclude results --exclude reports --exclude logs "$ROOT/" "$RUN/"
{
    echo "date        $(date)"
    echo "git         $(git -C "$ROOT" rev-parse --short HEAD 2>/dev/null)$(git -C "$ROOT" diff --quiet 2>/dev/null || echo ' + uncommitted changes')"
    echo "seeds       $SEEDS"
    echo "sim time    $T_MS ms = $ITER iterations x $DT s"
    echo "parallel    $J"
    echo "SOCE        MCELL_SOCE=${MCELL_SOCE:-1} SENSE=${MCELL_SOCE_SENSE:-local} DT=${MCELL_SOCE_DT:-1e-3}"
} | tee "$RUN/run_info.txt"

run_seed() {
    local s=$1 t0=$SECONDS st
    ( cd "$RUN" && MCELL_ITERATIONS=$ITER MCELL_TIME_STEP=$DT caffeinate -i "$PY" model.py -seed "$s" \
        > "logs/seed_$s.log" 2>&1 ) && st=ok || st="FAILED (see logs/seed_$s.log)"
    echo "seed $s: $st, wall $(( (SECONDS - t0) / 60 )) min" | tee -a "$RUN/run_info.txt"
}

for s in $SEEDS; do
    while (( $(jobs -rp | wc -l) >= J )); do sleep 5; done
    echo "seed $s started $(date +%H:%M)"
    run_seed "$s" &
done
wait
python3 "$ROOT/tools/runfiles.py" dedupe "$RUN" || echo "dedupe failed; the full model copy is kept" >&2

if (( PLOT )); then
    set +u   # conda's activate scripts use unset variables
    CONDA_BASE=${CONDA_BASE:-$(conda info --base 2>/dev/null || echo "$HOME/miniconda3")}
    { source "$CONDA_BASE/etc/profile.d/conda.sh" && conda activate "$CONDA_ENV" \
        && python "$ROOT/tools/plot_run.py" "$RUN" --smooth-ms 0.2; } \
        || echo "plotting skipped/failed; run: python tools/plot_run.py $RUN --smooth-ms 0.2" >&2
fi
echo "done: $RUN"
