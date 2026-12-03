#!/usr/bin/env python3
"""Mode selector for the unified improvement Routine (je-dict-1).

Picks ONE focus ("mode") for the current Routine run using a deterministic
debt-based weighted scheduler with bounded health nudges, then emits the choice
as JSON on stdout for prompts/routine2.md to act on.

Modes: polish, systemic-fix, accuracy-review, new-entries, candidates, wiki, audio,
conjugation-check, explore-groups, illustrations.
`candidates` self-suppresses while the candidate queue is sufficiently stocked
(counting closure and brainstorm candidates, not those from ezFurigana lookup
reports) unless ezFurigana rows wait for a verdict;
`systemic-fix` self-suppresses with no open batch-ready backlog item;
`accuracy-review` self-suppresses when the OpenRouter daily cap is spent; `wiki`
has weight 0 and runs only when its trigger fires (unharvested observations
above the threshold and at least N days since the last wiki run), at the
effective weight given in config "floors". `audio` (example recordings,
prompts/audio.md) self-suppresses while audio/config.json has production
disabled, the day's OpenRouter budget has less than audio_min_budget_usd left,
or fewer than audio_min_backlog examples wait to be recorded (new or stale)
unless audio_max_days_between_runs have passed since the last audio cycle.
`conjugation-check` (re-checks the verb and adjective conjugation tables,
prompts/routine2.md §D) has weight 0 like wiki and runs when at least
conjugation_check_min_days_between_runs days have passed since the last one
(every sixth Routine run at three days and two runs a day), at its "floors"
weight. `explore-groups` (curated groups for the Explore page,
prompts/explore_groups.md) self-suppresses while fewer than
explore_groups_min_ungrouped entries are in no curated group: it works through
the dictionary once, then wakes only when new entries have piled up (the mode
is out of enabled_modes since 2026-12-03, while the Explore page is on hold).
`illustrations` (code-drawn illustrations for entries, prompts/illustrations.md)
self-suppresses when the drawing tools are not installed in this environment,
and while illustrations_max_unreviewed or more drawings are on the site that
Tom has not reviewed yet, so unreviewed work cannot pile up.

Design: archive/enhancement/unified-routine-plan-2026-06-09.md §4 (updated by
enhancement/assessment-2026-09-02.md).

Determinism: there is no randomness. Each enabled mode accrues "debt" equal to
its (nudged, normalized) weight every run and resets to 0 when chosen; the
highest-debt eligible mode wins. Over many runs the realized mode proportions
converge to the configured weights, so the weekly mix is predictable and
auditable.

Usage:
    python3 pipeline/routine_next.py                # select, persist state, print JSON
    python3 pipeline/routine_next.py --dry-run      # select, print JSON, persist nothing
    python3 pipeline/routine_next.py --explain      # human-readable breakdown (no persist)
    python3 pipeline/routine_next.py --simulate 42  # in-memory: mode distribution over N runs
    python3 pipeline/routine_next.py --force-mode polish   # force a mode (no persist; manual testing)
"""
import argparse
import glob
import json
import re
import subprocess
import sys
from copy import deepcopy
from datetime import datetime, timezone
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
PIPELINE_DIR = PROJECT_ROOT / "pipeline"

CONFIG_FILE = PIPELINE_DIR / "routine-config.json"
STATE_FILE = PIPELINE_DIR / "routine-state.json"
LEDGER_FILE = PIPELINE_DIR / "openrouter-ledger.json"

ENTRIES_INDEX = PROJECT_ROOT / "entries_index.json"
CANDIDATES_FILE = PROJECT_ROOT / "candidate_words.json"
# Marker the ezFurigana stream writes in candidate notes (build/ezfurigana_lookups.py)
EZFURIGANA_MARK = "ezfurigana: looked up"
OBSERVATIONS_FILE = PROJECT_ROOT / "polishing" / "observations.md"
COMPREHENSIVE_PROGRESS = PROJECT_ROOT / "polishing" / "tasks" / "comprehensive" / "progress.txt"
XMODEL_PROGRESS = PROJECT_ROOT / "polishing" / "tasks" / "cross-model-review" / "progress.txt"
REVIEWS_DIR = PROJECT_ROOT / "reviews"
BACKLOG_QUEUE = PROJECT_ROOT / "planning" / "wiki" / "ideas" / "backlog-queue.json"
AUDIO_CONFIG = PROJECT_ROOT / "audio" / "config.json"
EXPLORE_GROUPS = PROJECT_ROOT / "explore" / "groups"
ILLUSTRATION_CATALOG = PROJECT_ROOT / "illustrations" / "catalog.json"
ILLUSTRATION_QUEUE = PROJECT_ROOT / "illustrations" / "queue.json"

ALL_MODES = ["polish", "systemic-fix", "accuracy-review", "new-entries",
             "candidates", "wiki", "audio", "conjugation-check", "explore-groups",
             "illustrations"]

DEFAULT_CONFIG = {
    "enabled_modes": ["polish", "systemic-fix", "accuracy-review", "new-entries",
                      "candidates", "wiki", "audio", "conjugation-check", "explore-groups",
                      "illustrations"],
    "weights": {
        "polish": 0.23,
        "systemic-fix": 0.16,
        "accuracy-review": 0.21,
        "new-entries": 0.14,
        "candidates": 0.05,
        "wiki": 0.0,
        "audio": 0.09,
        "conjugation-check": 0.0,
        "explore-groups": 0.12,
        "illustrations": 0.08,
    },
    "floors": {"wiki": 0.15, "conjugation-check": 0.3},
    "nudges": {
        "candidate_high_threshold": 400,
        "candidate_low_threshold": 60,
        "candidate_restock_threshold": 200,
        "seen_in_entry_high_threshold": 50,
        "observations_unharvested_lines": 40,
        "wiki_min_days_between_runs": 7,
        "conjugation_check_min_days_between_runs": 3.0,
        "audio_min_backlog": 150,
        "audio_max_days_between_runs": 3.0,
        "audio_high_backlog": 1500,
        "explore_groups_min_ungrouped": 300,
        "illustrations_max_unreviewed": 40,
        "illustrations_per_cycle": 2,
        "min_multiplier": 0.5,
        "max_multiplier": 2.0,
    },
    "anti_repeat_modes": ["new-entries", "accuracy-review", "systemic-fix",
                          "candidates", "wiki", "audio", "conjugation-check",
                          "explore-groups", "illustrations"],
    "anti_repeat_override_multiplier": 1.8,
    "openrouter": {"daily_cap_usd": 15.0, "per_session_cap_usd": 5.0,
                   "accuracy_daily_cap_usd": 10.0, "brainstorm_cap_usd": 0.5,
                   "self_check_cap_usd": 0.4, "audio_session_cap_usd": 4.8,
                   "audio_min_budget_usd": 0.5, "conjugation_check_cap_usd": 1.0},
}

STATE_DOC = "Auto-managed by pipeline/routine_next.py. Do not hand-edit."


# --------------------------------------------------------------------------- #
# IO helpers
# --------------------------------------------------------------------------- #
def today_str():
    return datetime.now(timezone.utc).date().isoformat()


def now_iso():
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


def load_json(path, default):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return deepcopy(default)


def write_json(path, obj):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)
        f.write("\n")


def load_config():
    """Load config, filling any missing top-level keys from DEFAULT_CONFIG."""
    cfg = load_json(CONFIG_FILE, DEFAULT_CONFIG)
    merged = deepcopy(DEFAULT_CONFIG)
    for k, v in cfg.items():
        if isinstance(v, dict) and isinstance(merged.get(k), dict):
            merged[k].update(v)
        else:
            merged[k] = v
    return merged


def load_state():
    st = load_json(STATE_FILE, {})
    st.setdefault("debt", {})
    for m in ALL_MODES:
        st["debt"].setdefault(m, 0.0)
    st.setdefault("history", [])
    st.setdefault("last_run_mode", None)
    st.setdefault("day_tally", {"date": None})
    return st


def parse_next(path):
    """Return the integer after the first 'next:' token, or None."""
    try:
        text = Path(path).read_text(encoding="utf-8")
    except FileNotFoundError:
        return None
    m = re.search(r"next:\s*(\d+)", text)
    return int(m.group(1)) if m else None


def load_backlog_queue():
    return load_json(BACKLOG_QUEUE, {"items": []})


EXHAUSTED_RECHECK_DAYS = 7


def _recently_exhausted(item, today):
    """True for a standing check whose detector found nothing in the last
    EXHAUSTED_RECHECK_DAYS days (scope_estimate 0, scope_measured_at recent).
    Without this, an exhausted item that sorts first wins every systemic-fix
    cycle and each cycle only re-measures it (2026-11-26/27: five times)."""
    if item.get("scope_estimate") != 0:
        return False
    try:
        measured = datetime.strptime(str(item.get("scope_measured_at"))[:10],
                                     "%Y-%m-%d").date()
    except ValueError:
        return False
    return (today - measured).days < EXHAUSTED_RECHECK_DAYS


def select_backlog_item(queue, today=None):
    """Return the highest-priority open, batch-ready backlog item, or None.

    Items recently measured at zero scope are passed over while any other
    item is available."""
    items = [it for it in queue.get("items", [])
             if it.get("status") == "open" and it.get("batch_ready")]
    if not items:
        return None
    today = today or datetime.now(timezone.utc).date()
    live = [it for it in items if not _recently_exhausted(it, today)]
    return sorted(live or items, key=lambda it: it.get("priority", 9999))[0]


# --------------------------------------------------------------------------- #
# Health signals (all cheap, read from files already on disk)
# --------------------------------------------------------------------------- #
def compute_signals():
    cand = load_json(CANDIDATES_FILE, {})
    candidates = cand.get("candidates", []) if isinstance(cand, dict) else []
    candidate_count = len(candidates)
    seen = 0
    ezfurigana = 0
    for c in candidates:
        try:
            text = json.dumps(c, ensure_ascii=False)
        except (TypeError, ValueError):
            continue
        if "seen in entry" in text:
            seen += 1
        if EZFURIGANA_MARK in text:
            ezfurigana += 1

    idx = load_json(ENTRIES_INDEX, {})
    entries = idx.get("entries", []) if isinstance(idx, dict) else []
    max_id = None
    for e in entries:
        m = re.match(r"(\d+)", str(e.get("id", "")))
        if m:
            v = int(m.group(1))
            max_id = v if max_id is None else max(max_id, v)

    unharvested = 0
    if OBSERVATIONS_FILE.exists():
        for line in OBSERVATIONS_FILE.read_text(encoding="utf-8").splitlines():
            if re.match(r"\s*-\s*\[", line):
                unharvested += 1

    queue = load_backlog_queue()
    open_backlog = sum(1 for it in queue.get("items", [])
                       if it.get("status") == "open" and it.get("batch_ready"))

    audio_cfg = load_json(AUDIO_CONFIG, {})
    audio_enabled = bool((audio_cfg.get("production") or {}).get("enabled"))

    return {
        "explore_ungrouped": explore_ungrouped(entries),
        **illustration_signals(),
        "audio_production_enabled": audio_enabled,
        "audio_backlog": audio_backlog() if audio_enabled else None,
        "candidate_count": candidate_count,
        "candidate_own_count": candidate_count - ezfurigana,
        "ezfurigana_pending": ezfurigana_pending(),
        "seen_in_entry_count": seen,
        "max_entry_id": max_id,
        "comprehensive_next": parse_next(COMPREHENSIVE_PROGRESS),
        "cross_model_review_next": parse_next(XMODEL_PROGRESS),
        "unharvested_observations": unharvested,
        "open_backlog_items": open_backlog,
    }


def illustration_tools_ok():
    """True when this environment can draw: Blender as a Python module, the image
    and font libraries, and rsvg-convert (illustrations/README.md)."""
    import importlib.util
    import shutil
    try:
        mods = all(importlib.util.find_spec(m) for m in ("bpy", "skimage", "fontTools"))
    except (ImportError, ValueError):
        mods = False
    return bool(mods and shutil.which("rsvg-convert"))


def illustration_signals():
    """Drawings Tom wants redrawn, words queued for a drawing, drawings on the site
    that he has not reviewed yet (illustrations/catalog.json, queue.json)."""
    catalog = load_json(ILLUSTRATION_CATALOG, {}).get("illustrations", [])
    queue = load_json(ILLUSTRATION_QUEUE, {}).get("items", [])
    return {
        "illustration_tools": illustration_tools_ok(),
        "illustrations_revise": sum(1 for i in catalog if i.get("status") == "revise"),
        "illustrations_queued": sum(1 for q in queue if q.get("status") == "queued"),
        "illustrations_unreviewed": sum(1 for i in catalog if i.get("status") == "published"),
    }


def explore_ungrouped(index_entries):
    """Entries that still wait for a curated group of the Explore page: in no
    group and not marked as deliberately left over (explore/groups/*.json,
    build/explore_groups.py); None if the index is empty."""
    ids = {e.get("id") for e in index_entries if e.get("id")}
    if not ids:
        return None
    grouped = set()
    for path in sorted(EXPLORE_GROUPS.glob("*.json")) if EXPLORE_GROUPS.exists() else []:
        data = load_json(path, {})
        if not isinstance(data, dict):
            continue
        for g in data.get("groups") or []:
            grouped.update(g.get("members") or [])
        grouped.update(data.get("leftover") or [])
    return len(ids - grouped)


def ezfurigana_pending():
    """ezFurigana lookup rows still waiting for a verdict
    (build/ezfurigana_lookups.py); 0 if none were received or they cannot be read."""
    try:
        sys.path.insert(0, str(PROJECT_ROOT / "build"))
        import ezfurigana_lookups
        return ezfurigana_lookups.pending_count()
    except Exception:  # noqa: BLE001 - a broken report must not stop the selector
        return 0


def audio_backlog():
    """Examples waiting to be recorded (new plus stale), from
    `audio_pipeline.py status`; None if the count cannot be read."""
    try:
        out = subprocess.run([sys.executable, str(PROJECT_ROOT / "build" / "audio_pipeline.py"),
                              "status"], capture_output=True, text=True, timeout=120,
                             cwd=PROJECT_ROOT)
        tiers = json.loads(out.stdout).get("tiers", {})
    except (OSError, ValueError, subprocess.SubprocessError):
        return None
    return sum(int(t.get("to_record", 0)) + int(t.get("stale", 0)) for t in tiers.values())


def days_since_mode(state, mode):
    """Days since the most recent run of `mode` in the persisted history
    (a large number if it never ran)."""
    latest = None
    for h in state.get("history", []) or []:
        if h.get("mode") != mode:
            continue
        try:
            at = datetime.fromisoformat(str(h.get("at")).replace("Z", "+00:00"))
        except ValueError:
            continue
        if at.tzinfo is None:
            at = at.replace(tzinfo=timezone.utc)
        latest = at if latest is None or at > latest else latest
    if latest is None:
        return 9999.0
    return (datetime.now(timezone.utc) - latest).total_seconds() / 86400.0


# --------------------------------------------------------------------------- #
# OpenRouter ledger
# --------------------------------------------------------------------------- #
def read_ledger(config):
    """Load the ledger; reset spend if the date rolled over. Returns
    (ledger_obj, spent, cap, remaining, was_reset)."""
    cap = float(config["openrouter"]["daily_cap_usd"])
    ledger = load_json(
        LEDGER_FILE,
        {"date": None, "daily_cap_usd": cap, "spent_usd": 0.0, "calls": []},
    )
    was_reset = False
    if ledger.get("date") != today_str():
        ledger = {
            "_doc": ledger.get("_doc", ""),
            "date": today_str(),
            "daily_cap_usd": cap,
            "spent_usd": 0.0,
            "calls": [],
        }
        was_reset = True
    else:
        ledger["daily_cap_usd"] = cap  # keep synced to config
    spent = float(ledger.get("spent_usd", 0.0))
    remaining = max(0.0, cap - spent)
    return ledger, spent, cap, remaining, was_reset


def accuracy_remaining(config, ledger):
    """What today's accuracy-review allowance (accuracy_daily_cap_usd) still
    holds, so the sweep cannot take the budget the self-checks, audio and
    brainstorming need."""
    acap = float(config["openrouter"].get("accuracy_daily_cap_usd",
                                          config["openrouter"]["daily_cap_usd"]))
    spent = sum(float(c.get("est_usd", 0.0)) for c in ledger.get("calls", []) or []
                if c.get("mode") == "accuracy-review")
    return max(0.0, acap - spent)


# --------------------------------------------------------------------------- #
# Scheduler
# --------------------------------------------------------------------------- #
def normalized_weights(config):
    enabled = list(config["enabled_modes"])
    w = {m: float(config["weights"].get(m, 0.0)) for m in enabled}
    s = sum(w.values()) or 1.0
    return {m: w[m] / s for m in enabled}, enabled


def compute_multipliers(signals, config, remaining, acc_remaining=None):
    """Bounded health multipliers per mode. accuracy-review is suppressed to 0
    when the daily OpenRouter budget is exhausted."""
    nz = config["nudges"]
    lo, hi = float(nz["min_multiplier"]), float(nz["max_multiplier"])

    def clamp(x):
        return max(lo, min(hi, x))

    mult = {m: 1.0 for m in ALL_MODES}
    reasons = {m: [] for m in ALL_MODES}

    # new-entries
    m = 1.0
    seen = signals.get("seen_in_entry_count")
    if seen is not None and seen >= nz["seen_in_entry_high_threshold"]:
        m *= 1.5
        reasons["new-entries"].append("seen-in-entry backlog high")
    cc = signals.get("candidate_count")
    if cc is not None and cc < nz["candidate_low_threshold"]:
        m *= 0.5
        reasons["new-entries"].append("candidates low (candidates mode restocks)")
    elif cc is not None and cc > nz["candidate_high_threshold"]:
        m *= 1.3
        reasons["new-entries"].append("candidates plentiful")
    mult["new-entries"] = clamp(m)

    # candidates (queue restock): hard suppression while the queue is
    # sufficiently stocked, so the mode only claims runs when there is real
    # restocking to do; boosted when the queue is nearly empty. Since the
    # 2026-08-11 cleanup the queue holds only vetted words, so the raw count
    # is a faithful signal of usable material.
    # The thresholds count only the mode's own streams (closure and
    # brainstorm): candidates from ezFurigana lookup reports
    # (build/ezfurigana_lookups.py) arrive in large batches when Tom receives
    # a report and must not stop the other streams (Tom, 2026-10-26). Rows of
    # a report still waiting for a verdict make the mode eligible.
    restock = nz.get("candidate_restock_threshold", 150)
    own = signals.get("candidate_own_count", cc)
    ez_pending = signals.get("ezfurigana_pending") or 0
    if own is not None:
        if own >= restock and ez_pending:
            reasons["candidates"].append(f"{ez_pending} ezFurigana rows waiting")
        elif own >= restock:
            mult["candidates"] = 0.0
            reasons["candidates"].append(
                f"queue sufficiently stocked ({own} >= {restock})")
        elif own < nz["candidate_low_threshold"]:
            mult["candidates"] = clamp(1.5)
            reasons["candidates"].append("queue low — restock urgent")

    # wiki: trigger-only. With weight 0 it never rotates; when the trigger
    # fires the mode runs once at the config "floors" effective weight.
    unharv = signals.get("unharvested_observations", 0) or 0
    days = signals.get("days_since_wiki", 9999.0)
    if days is None:
        days = 9999.0
    min_days = float(nz.get("wiki_min_days_between_runs", 7))
    if unharv >= nz["observations_unharvested_lines"] and days >= min_days:
        mult["wiki"] = 1.0
        reasons["wiki"].append(
            f"triggered: {unharv} unharvested observations, {days:.0f} days since last wiki run")
    else:
        mult["wiki"] = 0.0
        reasons["wiki"].append(
            f"not triggered ({unharv} unharvested < {nz['observations_unharvested_lines']} "
            f"or {days:.0f} days < {min_days:.0f})")

    # conjugation-check: trigger-only like wiki, on a clock. The deterministic
    # checks cost nothing, so the mode runs even when the model budget is spent
    # (params then give a zero model budget and the playbook skips that step).
    cdays = signals.get("days_since_conjugation_check", 9999.0)
    if cdays is None:
        cdays = 9999.0
    cmin = float(nz.get("conjugation_check_min_days_between_runs", 3.0))
    if cdays >= cmin:
        mult["conjugation-check"] = 1.0
        reasons["conjugation-check"].append(
            f"triggered: {cdays:.1f} days since the last conjugation check")
    else:
        mult["conjugation-check"] = 0.0
        reasons["conjugation-check"].append(
            f"not triggered ({cdays:.1f} days < {cmin:.1f})")

    # accuracy-review: hard suppression when out of budget. The session budget
    # is rounded to cents (build_params), so a remainder under one cent is none.
    if remaining < 0.01:
        mult["accuracy-review"] = 0.0
        reasons["accuracy-review"].append("OpenRouter daily cap reached")
    elif acc_remaining is not None and acc_remaining < 0.5:
        mult["accuracy-review"] = 0.0
        reasons["accuracy-review"].append("today's accuracy-review allowance spent")

    # audio: suppressed until production is enabled (audio repository in place)
    # and while the day's OpenRouter budget cannot pay for a useful batch
    if not signals.get("audio_production_enabled"):
        mult["audio"] = 0.0
        reasons["audio"].append("audio production disabled in audio/config.json")
    elif remaining < float(config["openrouter"].get("audio_min_budget_usd", 0.5)):
        mult["audio"] = 0.0
        reasons["audio"].append("OpenRouter daily budget too low for an audio batch")
    else:
        # Nearly every example is recorded, so audio runs only when enough
        # new or edited examples wait (or a small backlog has waited too long)
        backlog = signals.get("audio_backlog")
        adays = signals.get("days_since_audio", 9999.0)
        if adays is None:
            adays = 9999.0
        amin = int(nz.get("audio_min_backlog", 150))
        amax_days = float(nz.get("audio_max_days_between_runs", 3.0))
        ahigh = int(nz.get("audio_high_backlog", 1500))
        if backlog is not None and backlog <= 0:
            mult["audio"] = 0.0
            reasons["audio"].append("no examples waiting to be recorded")
        elif backlog is not None and backlog < amin and adays < amax_days:
            mult["audio"] = 0.0
            reasons["audio"].append(
                f"only {backlog} examples waiting (< {amin}) and {adays:.1f} days "
                f"since the last audio cycle (< {amax_days:.0f})")
        elif backlog is not None and backlog >= ahigh:
            mult["audio"] = clamp(2.0)
            reasons["audio"].append(f"large backlog: {backlog} examples waiting")
        elif backlog is not None:
            reasons["audio"].append(f"{backlog} examples waiting to be recorded")

    # explore-groups: works through the dictionary once, then sleeps until
    # enough new entries wait to be placed in a curated group
    ung = signals.get("explore_ungrouped")
    umin = int(nz.get("explore_groups_min_ungrouped", 300))
    if ung is not None and ung < umin:
        mult["explore-groups"] = 0.0
        reasons["explore-groups"].append(
            f"only {ung} entries outside a curated group (< {umin})")
    elif ung is not None:
        reasons["explore-groups"].append(f"{ung} entries not yet in a curated group")

    # illustrations: needs the drawing tools; pauses while too many drawings wait
    # for Tom's review, unless he has asked for a redraw
    unrev = signals.get("illustrations_unreviewed") or 0
    redraw = signals.get("illustrations_revise") or 0
    imax = int(nz.get("illustrations_max_unreviewed", 40))
    if signals.get("illustration_tools") is False:
        mult["illustrations"] = 0.0
        reasons["illustrations"].append("drawing tools not installed in this environment")
    elif redraw:
        reasons["illustrations"].append(f"{redraw} drawing(s) Tom asked to have redrawn")
    elif unrev >= imax:
        mult["illustrations"] = 0.0
        reasons["illustrations"].append(
            f"{unrev} drawings on the site wait for Tom's review (>= {imax})")
    else:
        reasons["illustrations"].append(
            f"{signals.get('illustrations_queued') or 0} words queued, {unrev} drawings unreviewed")

    # systemic-fix: hard suppression when there is no open, batch-ready backlog
    if signals.get("open_backlog_items", 0) <= 0:
        mult["systemic-fix"] = 0.0
        reasons["systemic-fix"].append("no open batch-ready backlog items")

    return mult, reasons


def select_mode(config, state, mult, forced=None):
    """Run one selection. Returns (choice, new_debt, eff, norm, enabled, source).

    On forced selection the debt dict is returned unchanged (forcing a mode for
    manual testing must not perturb the natural rotation)."""
    norm, enabled = normalized_weights(config)
    debt = {m: float(state["debt"].get(m, 0.0)) for m in ALL_MODES}
    floors = config.get("floors", {}) or {}
    eff = {}
    for m in enabled:
        eff[m] = norm[m] * mult.get(m, 1.0)
        if norm[m] <= 0 and mult.get(m, 0.0) > 0 and floors.get(m):
            eff[m] = float(floors[m]) * mult.get(m, 1.0)

    if forced is not None:
        return forced, debt, eff, norm, enabled, "forced"

    # Smooth weighted round robin: accrue each enabled mode's effective weight,
    # pick the highest-debt eligible mode, then subtract the total effective
    # weight from the winner (NOT reset to 0 — that would discard the fractional
    # remainder and systematically under-pick the heaviest mode). Subtracting the
    # total preserves the remainder, so long-run proportions equal eff/total.
    total = sum(eff[m] for m in enabled) or 1.0
    for m in enabled:
        debt[m] += eff[m]

    last = state.get("last_run_mode")
    override = float(config.get("anti_repeat_override_multiplier", 1.8))
    anti = set(config.get("anti_repeat_modes", []))
    eligible = []
    for m in enabled:
        if eff[m] <= 0:
            continue  # suppressed (e.g. budget exhausted)
        if m == last and m in anti and mult.get(m, 1.0) < override:
            continue  # anti-repeat: don't run a heavy mode twice in a row
        eligible.append(m)
    if not eligible:
        eligible = [m for m in enabled if eff[m] > 0]
    if not eligible:
        # Everything suppressed (no budget, stocked queue, no backlog): polish
        # is the one mode that always has work.
        eligible = ["polish"] if "polish" in enabled else [enabled[0]]

    def key(m):
        return (debt[m], norm.get(m, 0.0), -enabled.index(m))

    choice = max(eligible, key=key)
    debt[choice] -= total
    return choice, debt, eff, norm, enabled, "scheduler"


def build_params(choice, signals, config, remaining, acc_remaining=None):
    if choice == "polish":
        return {"start_id": signals.get("comprehensive_next")}
    if choice == "new-entries":
        cc = signals.get("candidate_count")
        low = cc is not None and cc < config["nudges"]["candidate_low_threshold"]
        return {"prefer": "closure_and_brainstorm", "approx_count": 20,
                "candidates_low": bool(low)}
    if choice == "accuracy-review":
        per = float(config["openrouter"]["per_session_cap_usd"])
        if acc_remaining is not None:
            per = min(per, acc_remaining)
        return {
            "start_id": signals.get("cross_model_review_next"),
            "openrouter_session_budget_usd": round(min(remaining, per), 2),
        }
    if choice == "candidates":
        cc = signals.get("candidate_own_count", signals.get("candidate_count")) or 0
        restock = config["nudges"].get("candidate_restock_threshold", 100)
        bcap = float(config["openrouter"].get("brainstorm_cap_usd", 0.5))
        return {
            "approx_new": max(40, min(80, restock + 40 - cc)),
            "source": "closure_and_brainstorm",
            "ezfurigana_pending": signals.get("ezfurigana_pending") or 0,
            "openrouter_session_budget_usd": round(max(0.0, min(remaining, bcap)), 2),
        }
    if choice == "wiki":
        return {}
    if choice == "explore-groups":
        return {"ungrouped": signals.get("explore_ungrouped"), "approx_entries": 700}
    if choice == "illustrations":
        return {"redraw": signals.get("illustrations_revise") or 0,
                "queued": signals.get("illustrations_queued") or 0,
                "unreviewed": signals.get("illustrations_unreviewed") or 0,
                "drawings": int(config["nudges"].get("illustrations_per_cycle", 2))}
    if choice == "conjugation-check":
        cap = float(config["openrouter"].get("conjugation_check_cap_usd", 1.0))
        return {"model_tables": 1000,
                "openrouter_session_budget_usd": round(max(0.0, min(remaining, cap)), 2)}
    if choice == "audio":
        cap = float(config["openrouter"].get("audio_session_cap_usd", 4.8))
        return {"openrouter_session_budget_usd": round(min(remaining, cap), 2)}
    if choice == "systemic-fix":
        item = select_backlog_item(load_backlog_queue())
        if not item:
            return {"backlog_item": None,
                    "note": "No open batch-ready backlog item."}
        return {"backlog_item": {k: item.get(k) for k in
                                 ("id", "title", "detect", "filter", "fix_type",
                                  "verify", "source", "severity", "scope_estimate",
                                  "notes")}}
    return {}


def build_reason(choice, source, reasons, eff):
    bits = []
    if source == "forced":
        bits.append("forced via --force-mode")
    else:
        bits.append(f"highest scheduler debt among eligible modes")
    if reasons.get(choice):
        bits.append("; ".join(reasons[choice]))
    return f"{choice}: " + "; ".join(bits)


# --------------------------------------------------------------------------- #
# Persistence
# --------------------------------------------------------------------------- #
def persist(state, choice, debt, ledger):
    state["_doc"] = STATE_DOC
    state["debt"] = {m: round(debt.get(m, 0.0), 6) for m in ALL_MODES}
    state["last_run_mode"] = choice
    hist = state.get("history", [])
    hist.append({"at": now_iso(), "mode": choice})
    state["history"] = hist[-400:]  # several cycles per run: keep over a week of picks for days_since_mode
    dt = state.get("day_tally", {}) or {}
    if dt.get("date") != today_str():
        dt = {"date": today_str()}
    dt[choice] = int(dt.get(choice, 0)) + 1
    state["day_tally"] = dt
    write_json(STATE_FILE, state)
    write_json(LEDGER_FILE, ledger)


# --------------------------------------------------------------------------- #
# Output modes
# --------------------------------------------------------------------------- #
def run_simulate(config, state, signals, remaining, n):
    sim = deepcopy(state)
    mult, _ = compute_multipliers(signals, config, remaining)
    tally = {}
    for _ in range(n):
        choice, debt, _eff, _norm, _enabled, _src = select_mode(config, sim, mult)
        sim["debt"] = debt
        sim["last_run_mode"] = choice
        tally[choice] = tally.get(choice, 0) + 1
    norm, enabled = normalized_weights(config)
    print(f"Simulated {n} runs (static current signals):\n")
    print(f"  {'mode':<16}{'picked':>8}{'realized':>12}{'base wt':>12}")
    print("  " + "-" * 46)
    for m in enabled:
        cnt = tally.get(m, 0)
        print(f"  {m:<16}{cnt:>8}{cnt / n * 100:>11.1f}%{norm[m] * 100:>11.1f}%")
    print()
    return tally


def run_explain(config, signals, state, ledger, spent, cap, remaining, mult, reasons,
                choice, debt_before, eff, source):
    print("=== routine_next: selection explanation ===\n")
    print("Signals:")
    for k, v in signals.items():
        print(f"  {k:<26} {v}")
    print(f"\nOpenRouter: spent ${spent:.2f} / cap ${cap:.2f}  (remaining ${remaining:.2f})")
    norm, enabled = normalized_weights(config)
    print(f"\n{'mode':<16}{'norm wt':>10}{'mult':>8}{'eff':>10}{'debt(before)':>14}")
    print("-" * 58)
    for m in enabled:
        flags = (" *suppressed" if eff.get(m, 0) <= 0 else "")
        print(f"{m:<16}{norm[m]:>10.3f}{mult.get(m,1.0):>8.2f}{eff.get(m,0):>10.3f}"
              f"{state['debt'].get(m,0.0):>14.3f}{flags}")
        if reasons.get(m):
            print(f"    nudge: {'; '.join(reasons[m])}")
    print(f"\nlast_run_mode: {state.get('last_run_mode')}  "
          f"(anti-repeat: {config.get('anti_repeat_modes')})")
    print(f"\n=> CHOICE: {choice}  ({source})")
    print(f"   {build_reason(choice, source, reasons, eff)}")
    print("\n(--explain does not persist state.)")


# --------------------------------------------------------------------------- #
# Main
# --------------------------------------------------------------------------- #
def main():
    ap = argparse.ArgumentParser(description="Select the next Routine mode.")
    ap.add_argument("--dry-run", action="store_true",
                    help="Select and print JSON but persist nothing.")
    ap.add_argument("--explain", action="store_true",
                    help="Human-readable breakdown of the decision (no persist).")
    ap.add_argument("--simulate", type=int, metavar="N",
                    help="Print the mode distribution over N in-memory runs (no persist).")
    ap.add_argument("--force-mode", metavar="MODE", choices=ALL_MODES,
                    help="Force a specific mode (no persist; for manual testing).")
    args = ap.parse_args()

    config = load_config()
    state = load_state()
    signals = compute_signals()
    signals["days_since_wiki"] = round(days_since_mode(state, "wiki"), 1)
    signals["days_since_conjugation_check"] = round(days_since_mode(state, "conjugation-check"), 1)
    signals["days_since_audio"] = round(days_since_mode(state, "audio"), 1)
    ledger, spent, cap, remaining, _reset = read_ledger(config)

    if args.simulate is not None:
        run_simulate(config, state, signals, remaining, args.simulate)
        return 0

    acc_rem = accuracy_remaining(config, ledger)
    mult, reasons = compute_multipliers(signals, config, remaining, acc_rem)
    debt_before = deepcopy(state["debt"])
    choice, debt, eff, norm, enabled, source = select_mode(
        config, state, mult, forced=args.force_mode
    )

    if args.explain:
        run_explain(config, signals, state, ledger, spent, cap, remaining,
                    mult, reasons, choice, debt_before, eff, source)
        return 0

    params = build_params(choice, signals, config, remaining, acc_rem)
    output = {
        "mode": choice,
        "params": params,
        "reason": build_reason(choice, source, reasons, eff),
        "signals": signals,
        "openrouter": {
            "spent_today_usd": round(spent, 4),
            "daily_cap_usd": round(cap, 2),
            "remaining_usd": round(remaining, 4),
            "accuracy_remaining_usd": round(acc_rem, 4),
            "session_budget_usd": params.get("openrouter_session_budget_usd"),
        },
        "generated_at": now_iso(),
        "source": source,
        "state_persisted": not (args.dry_run or args.force_mode),
    }

    if not args.dry_run and not args.force_mode:
        persist(state, choice, debt, ledger)

    print(json.dumps(output, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
