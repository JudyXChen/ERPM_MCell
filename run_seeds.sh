#!/usr/bin/env bash
# Run the model for several seeds into runs/<name>/, then plot the seed-averaged result.
#
# Usage:
#   ./run_seeds.sh [-n N_SEEDS | -s "SEED SEED ..."] [-t SIM_MS] [-j PARALLEL] [-o NAME] [-d TIME_STEP] [-c CHECK_MS] [-P]
#
#   -n N         run seeds 1..N                                   (default: 1 seed, seed 1)
#   -s "1 5 9"   run exactly these seeds (overrides -n)
#   -t MS        simulated time in ms                             (default: 35)
#   -j J         seeds run at the same time, one CPU core each    (default: 1)
#   -o NAME      run directory runs/NAME                          (default: <MS>ms_<n>seeds_<date-time>)
#   -d DT        MCell time step in s                             (default: 1e-7; do not go coarser)
#   -c MS        stop a seed at MS ms if no RyR has opened by then (default: off; see soce.py)
#   -P           skip plotting
#
# Each seed runs the model files in this folder directly (no copy); runs/NAME holds only outputs:
#   run_info.txt          settings, git commit, per-seed status
#   logs/seed_N.log       MCell output and progress lines (t, open RyR, RyR openings, ER/cytosol Ca)
#   logs/model.diff       uncommitted model edits at launch (parameters.py tables excluded), if any
#   react_data/seed_0000N/  counts;  results/  plots (mean over the finished seeds)
# The model is read when a seed starts (about the first minute); edits after that do not affect it.
#
# Stop a running seed by hand: touch runs/NAME/STOP_<seed> (or runs/NAME/STOP for all). The seed ends
# within 1 ms simulated time and writes its counts; killing the process can lose buffered counts.
#
# Environment (passed through to soce.py):
#   MCELL_SOCE=0                 Orai stay closed (default 1 = on)
#   MCELL_SOCE_SENSE=global      STIM reads whole-ER Ca (default local)
#   MCELL_SOCE_DT=1e-3           STIM sensing window, s (default 1e-3)
#   MCELL_PROGRESS_MS=10         progress line period in the logs (0 = off)
#   PY, MCELL_PATH               MCell Python and MCell folder (default: the macOS CellBlender bundle;
#                                on another machine put both in mcell_paths.env, see run_server.sh)
#
# Wall time: about 6-7 min per simulated ms per seed at 1e-7 s on one core (35 ms ~ 4 h, 2 s ~ 9 days).
# The voltage tables in parameters.py must cover the run (rates hold their last value after the end);
# regenerate with: python tools/make_voltage_tables.py --end <s>.
set -euo pipefail
cd "$(dirname "$0")"
ROOT=$(pwd)

# Machine-specific paths (PY, MCELL_PATH, CONDA_ENV) can live in mcell_paths.env next to this script (gitignored).
[[ -f "$ROOT/mcell_paths.env" ]] && source "$ROOT/mcell_paths.env"
BLENDER_RES=/Applications/Blender-4.4.3-CellBlender/blender.app/Contents/Resources/4.4
export MCELL_PATH="${MCELL_PATH:-$BLENDER_RES/extensions/system/cellblender/extensions/mcell}"
PY="${PY:-$BLENDER_RES/python/bin/python3.11}"          # Python that can import mcell
CONDA_ENV="${CONDA_ENV:-erpm}"                         # env with matplotlib + ../ERPM for plotting

N=1; SEEDS=""; T_MS=35; J=1; NAME=""; DT=1e-7; PLOT=1; CHECK_MS=0
while getopts "n:s:t:j:o:d:c:Ph" opt; do
    case $opt in
        n) N=$OPTARG ;; s) SEEDS=$OPTARG ;; t) T_MS=$OPTARG ;; j) J=$OPTARG ;;
        o) NAME=$OPTARG ;; d) DT=$OPTARG ;; c) CHECK_MS=$OPTARG ;; P) PLOT=0 ;;
        *) sed -n '2,36p' "$0"; exit 1 ;;
    esac
done
[[ -z "$SEEDS" ]] && SEEDS=$(seq -s " " 1 "$N")
NSEEDS=$(echo $SEEDS | wc -w | tr -d ' ')
ITER=$(python3 -c "print(round($T_MS * 1e-3 / $DT))")
NAME=${NAME:-${T_MS}ms_${NSEEDS}seeds_$(date +%Y%m%d-%H%M)}
RUN=$ROOT/runs/$NAME
export MCELL_RYR_CHECK_MS=$CHECK_MS

[[ -x "$PY" ]] || { echo "MCell Python not found: $PY (set PY=...)" >&2; exit 1; }
[[ -d "$MCELL_PATH/lib" ]] || { echo "MCELL_PATH has no lib/: $MCELL_PATH" >&2; exit 1; }
TABLE_END=$(grep -B1 '^\] # vscc_rate_scaled' parameters.py | head -1 | sed 's/^ *\[\([^,]*\),.*/\1/')
python3 -c "import sys; sys.exit($T_MS * 1e-3 > $TABLE_END + 1e-9)" \
    || echo "WARNING: run $T_MS ms > voltage tables ($TABLE_END s); see header" >&2
[[ -e "$RUN" ]] && { echo "$RUN exists; choose another -o NAME" >&2; exit 1; }

mkdir -p "$RUN/logs"
if ! git diff --quiet -- . ':!parameters.py' 2>/dev/null; then
    git diff -- . ':!parameters.py' > "$RUN/logs/model.diff"
fi
{
    echo "date        $(date)"
    echo "host        $(hostname)"
    echo "git         $(git rev-parse --short HEAD 2>/dev/null)$(git diff --quiet 2>/dev/null || echo ' + uncommitted changes (logs/model.diff)')"
    echo "seeds       $SEEDS"
    echo "sim time    $T_MS ms = $ITER iterations x $DT s (voltage tables to $TABLE_END s)"
    echo "parallel    $J"
    echo "RyR check   ${CHECK_MS} ms (0 = off), min ${MCELL_RYR_CHECK_MIN:-1} opening"
    echo "SOCE        MCELL_SOCE=${MCELL_SOCE:-1} SENSE=${MCELL_SOCE_SENSE:-local} DT=${MCELL_SOCE_DT:-1e-3}"
} | tee "$RUN/run_info.txt"

KEEP_AWAKE=""; command -v caffeinate >/dev/null && KEEP_AWAKE="caffeinate -i"   # macOS only
run_seed() {
    local s=$1 t0=$SECONDS st
    ( cd "$RUN" && MCELL_ITERATIONS=$ITER MCELL_TIME_STEP=$DT $KEEP_AWAKE "$PY" "$ROOT/model.py" -seed "$s" \
        > "logs/seed_$s.log" 2>&1 ) && st=ok || st="FAILED (see logs/seed_$s.log)"
    for f in "$RUN"/react_data/seed_$(printf %05d "$s")/STOPPED_*.txt; do
        [[ -e "$f" ]] && st="$st, $(cat "$f")"
    done
    echo "seed $s: $st, wall $(( (SECONDS - t0) / 60 )) min" | tee -a "$RUN/run_info.txt"
}

for s in $SEEDS; do
    while (( $(jobs -rp | wc -l) >= J )); do sleep 5; done
    echo "seed $s started $(date +%H:%M)"
    run_seed "$s" &
done
wait

if (( PLOT )); then
    set +u   # conda's activate scripts use unset variables
    CONDA_BASE=${CONDA_BASE:-$(conda info --base 2>/dev/null || echo "$HOME/miniconda3")}
    { source "$CONDA_BASE/etc/profile.d/conda.sh" && conda activate "$CONDA_ENV" \
        && python "$ROOT/tools/plot_run.py" "$RUN" --smooth-ms 0.2; } \
        || echo "plotting skipped/failed; run: python tools/plot_run.py $RUN --smooth-ms 0.2" >&2
fi
echo "done: $RUN"
