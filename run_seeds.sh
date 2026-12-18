#!/usr/bin/env bash
# Run one CellBlender scene for several seeds into runs/<name>/, then plot the seed-averaged result.
#
# Usage:
#   ./run_seeds.sh [-m SCENE] [-n N_SEEDS | -s "SEED SEED ..."] [-t SIM_MS] [-j PARALLEL] [-o NAME] [-d TIME_STEP] [-c CHECK_MS] [-P]
#
#   -m SCENE     the scene: a .blend under model/ (or its _files/mcell/output_data folder)
#                (default: model/ideal_geom/tube_ER/soce_on.blend; control: .../soce_off.blend)
#   -n N         run seeds 1..N                                   (default: 1 seed, seed 1)
#   -s "1 5 9"   run exactly these seeds (overrides -n)
#   -t MS        simulated time in ms                             (default: 100, the scenes' own length)
#   -j J         seeds run at the same time, one CPU core each    (default: 1)
#   -o NAME      run directory runs/NAME                          (default: <MS>ms_<n>seeds_<date-time>)
#   -d DT        MCell time step in s                             (default: 1e-7; do not go coarser)
#   -c MS        stop a seed at MS ms if no RyR has opened by then (default: off; see soce.py)
#   -P           skip plotting
#
# Each seed runs the scene's exported files (<scene>_files/mcell/output_data/) directly (no copy);
# runs/NAME holds only outputs:
#   run_info.txt          scene, settings, git commit, per-seed status
#   model_dir.txt         the scene's output_data folder (relative to the repository; read by the plot tools)
#   logs/seed_N.log       MCell output and progress lines (t, open RyR, RyR openings, ER/cytosol Ca)
#   logs/model.diff       uncommitted edits to the scene at launch (git status; diff without rate tables
#                         and data model), if any
#   react_data/seed_0000N/  counts;  results/  plots (mean over the finished seeds)
# The model is read when a seed starts (about the first minute); edits or exports after that do not affect it.
#
# Stop a running seed by hand: touch runs/NAME/STOP_<seed> (or runs/NAME/STOP for all). The seed ends
# within 1 ms simulated time and writes its counts; killing the process can lose buffered counts.
#
# SOCE on/off is the scene (soce_on / soce_off); local or global STIM sensing and the sensing window
# are scene parameters (SOCE_sense_global, SOCE_sense_dt), changed in CellBlender.
#
# Environment (passed through to soce.py):
#   MCELL_PROGRESS_MS=10         progress line period in the logs (0 = off)
#   MCELL_SNAP_MS=5              Ca2/Ca2_ER position snapshots every 5 ms for spatial profiles (0 = off)
#   PY, MCELL_PATH               MCell Python and MCell folder (default: the macOS CellBlender bundle;
#                                on another machine put both in mcell_paths.env, see run_server.sh)
#
# Wall time: about 6-7 min per simulated ms per seed at 1e-7 s on one core (35 ms ~ 4 h, 2 s ~ 9 days).
# The scene's voltage tables must cover the run (rates hold their last value after the end);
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

SCENE=model/ideal_geom/tube_ER/soce_on.blend
N=1; SEEDS=""; T_MS=100; J=1; NAME=""; DT=1e-7; PLOT=1; CHECK_MS=0
while getopts "m:n:s:t:j:o:d:c:Ph" opt; do
    case $opt in
        m) SCENE=$OPTARG ;;
        n) N=$OPTARG ;; s) SEEDS=$OPTARG ;; t) T_MS=$OPTARG ;; j) J=$OPTARG ;;
        o) NAME=$OPTARG ;; d) DT=$OPTARG ;; c) CHECK_MS=$OPTARG ;; P) PLOT=0 ;;
        *) sed -n '2,40p' "$0"; exit 1 ;;
    esac
done
for v in MCELL_SOCE MCELL_SOCE_SENSE MCELL_SOCE_DT MCELL_SOCE_RADIUS; do
    [[ -n "${!v:-}" ]] && { echo "$v is no longer read: SOCE on/off is the scene (-m .../soce_off.blend);" \
        "sensing is set by the scene parameters SOCE_sense_global, SOCE_sense_dt, SOCE_sense_radius" >&2; exit 1; }
done
case $SCENE in
    *.blend) MODEL=${SCENE%.blend}_files/mcell/output_data ;;
    *) MODEL=$SCENE ;;
esac
MODEL=$(cd "$MODEL" 2>/dev/null && pwd) || { echo "no exported scene at ${SCENE%.blend}_files/mcell/output_data" >&2; exit 1; }
[[ -f "$MODEL/model.py" ]] || { echo "$MODEL has no model.py: export the scene first (python3 tools/scenes.py export)" >&2; exit 1; }
MODEL_REL=${MODEL#$ROOT/}
param() { awk -v n="$1" '$1 == n {print $2; exit}' "$MODEL/model.bngl"; }
[[ -z "$SEEDS" ]] && SEEDS=$(seq -s " " 1 "$N")
NSEEDS=$(echo $SEEDS | wc -w | tr -d ' ')
ITER=$(python3 -c "print(round($T_MS * 1e-3 / $DT))")
NAME=${NAME:-${T_MS}ms_${NSEEDS}seeds_$(date +%Y%m%d-%H%M)}
RUN=$ROOT/runs/$NAME
export MCELL_RYR_CHECK_MS=$CHECK_MS

[[ -x "$PY" ]] || { echo "MCell Python not found: $PY (set PY=...)" >&2; exit 1; }
[[ -d "$MCELL_PATH/lib" ]] || { echo "MCELL_PATH has no lib/: $MCELL_PATH" >&2; exit 1; }
TABLE_END=$(grep -B1 '^\] # var_rate_rxn_VSCC_0' "$MODEL/parameters.py" | head -1 | sed 's/^ *\[\([^,]*\),.*/\1/')
python3 -c "import sys; sys.exit($T_MS * 1e-3 > $TABLE_END + 1e-9)" \
    || echo "WARNING: run $T_MS ms > voltage tables ($TABLE_END s); see header" >&2
[[ -e "$RUN" ]] && { echo "$RUN exists; choose another -o NAME" >&2; exit 1; }

mkdir -p "$RUN/logs"
SCENE_DIR=$(dirname "$(dirname "$MODEL_REL")")     # <scene>_files
DIFF_ARGS=(-- "$SCENE_DIR" "${SCENE_DIR%_files}.blend" ':!*/parameters.py' ':!*/Scene.data_model.json')
SCENE_STATUS=$(git status --porcelain "${DIFF_ARGS[@]::3}" 2>/dev/null || true)   # edited or not yet committed
if [[ -n "$SCENE_STATUS" ]]; then
    { echo "$SCENE_STATUS"; echo; git diff --stat "${DIFF_ARGS[@]::3}"; echo; git diff "${DIFF_ARGS[@]}"; } \
        > "$RUN/logs/model.diff"
fi
echo "$MODEL_REL" > "$RUN/model_dir.txt"
{
    echo "date        $(date)"
    echo "host        $(hostname)"
    echo "scene       ${SCENE_DIR%_files}.blend ($MODEL_REL)"
    echo "git         $(git rev-parse --short HEAD 2>/dev/null)${SCENE_STATUS:+ + uncommitted scene changes (logs/model.diff)}"
    echo "seeds       $SEEDS"
    echo "sim time    $T_MS ms = $ITER iterations x $DT s (voltage tables to $TABLE_END s)"
    echo "parallel    $J"
    echo "RyR check   ${CHECK_MS} ms (0 = off), min ${MCELL_RYR_CHECK_MIN:-1} opening"
    echo "SOCE        SOCE_on=$(param SOCE_on) SOCE_sense_global=$(param SOCE_sense_global) SOCE_sense_dt=$(param SOCE_sense_dt) SOCE_sense_radius=$(param SOCE_sense_radius)"
} | tee "$RUN/run_info.txt"

KEEP_AWAKE=""; command -v caffeinate >/dev/null && KEEP_AWAKE="caffeinate -i"   # macOS only
run_seed() {
    local s=$1 t0=$SECONDS st
    ( cd "$RUN" && MCELL_ITERATIONS=$ITER MCELL_TIME_STEP=$DT $KEEP_AWAKE "$PY" -B "$MODEL/model.py" -seed "$s" \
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
