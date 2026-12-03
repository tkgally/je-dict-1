"""Unit tests for the unified Routine mode selector (pipeline/routine_next.py).

Exercises the pure scheduler logic in isolation — no disk writes — by
constructing config/state/signals dicts and calling the module functions
directly. Matches the repo convention (unittest, plain asserts).

Run with:  python3 -m unittest build.tests.test_routine_next
"""
import importlib.util
import unittest
from copy import deepcopy
from pathlib import Path

# Load pipeline/routine_next.py by path (hyphenated dir, not importable normally).
_MOD_PATH = Path(__file__).resolve().parents[2] / "pipeline" / "routine_next.py"
_spec = importlib.util.spec_from_file_location("routine_next", _MOD_PATH)
rn = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(rn)


def base_config(enabled=None):
    cfg = deepcopy(rn.DEFAULT_CONFIG)
    if enabled is not None:
        cfg["enabled_modes"] = enabled
    return cfg


def fresh_state():
    return {
        "debt": {m: 0.0 for m in rn.ALL_MODES},
        "history": [],
        "last_run_mode": None,
        "day_tally": {"date": None},
    }


def neutral_signals():
    # candidate_count above the low threshold (60) but below the restock
    # threshold (200) -> no nudges triggered and the candidates mode is
    # active; open_backlog_items > 0 so systemic-fix is active; wiki not
    # triggered (no unharvested observations).
    return {
        "audio_production_enabled": True,
        "candidate_count": 80,
        "seen_in_entry_count": 0,
        "max_entry_id": 29000,
        "comprehensive_next": 5936,
        "cross_model_review_next": 1,
        "unharvested_observations": 0,
        "open_backlog_items": 5,
        "days_since_wiki": 30.0,
        "days_since_conjugation_check": 0.2,
        "audio_backlog": 400,
        "days_since_audio": 0.5,
        "explore_ungrouped": 20000,
        "illustration_tools": True,
        "illustrations_revise": 0,
        "illustrations_queued": 30,
        "illustrations_unreviewed": 4,
    }


def simulate(config, signals, remaining, n, state=None):
    state = state or fresh_state()
    mult, _ = rn.compute_multipliers(signals, config, remaining)
    tally = {}
    for _ in range(n):
        choice, debt, *_ = rn.select_mode(config, state, mult)
        state["debt"] = debt
        state["last_run_mode"] = choice
        tally[choice] = tally.get(choice, 0) + 1
    return tally, state


class TestScheduler(unittest.TestCase):
    def test_pure_scheduler_converges_to_weights(self):
        # With anti-repeat disabled, the debt scheduler is exact largest-remainder:
        # realized proportions match the normalized weights very tightly.
        cfg = base_config()
        cfg["anti_repeat_modes"] = []
        n = 5000
        tally, _ = simulate(cfg, neutral_signals(), remaining=5.0, n=n)
        norm, enabled = rn.normalized_weights(cfg)
        for m in enabled:
            realized = tally.get(m, 0) / n
            self.assertLess(
                abs(realized - norm[m]), 0.012,
                f"{m}: realized {realized:.3f} vs target {norm[m]:.3f}",
            )

    def test_realconfig_proportions_stay_near_weights(self):
        # The default config's anti-repeat rule perturbs proportions slightly but
        # must never starve a mode: every enabled mode stays within ~4 points of
        # its target weight.
        cfg = base_config()
        n = 5000
        tally, _ = simulate(cfg, neutral_signals(), remaining=5.0, n=n)
        norm, enabled = rn.normalized_weights(cfg)
        for m in enabled:
            realized = tally.get(m, 0) / n
            self.assertLess(
                abs(realized - norm[m]), 0.04,
                f"{m}: realized {realized:.3f} vs target {norm[m]:.3f}",
            )
            if norm[m] > 0:  # trigger-only modes (wiki) never rotate
                self.assertGreater(tally.get(m, 0), 0)

    def test_removed_mode_never_selected(self):
        cfg = base_config(enabled=["polish", "accuracy-review", "new-entries", "wiki"])
        tally, _ = simulate(cfg, neutral_signals(), remaining=5.0, n=2000)
        self.assertNotIn("systemic-fix", tally)

    def test_accuracy_review_suppressed_below_one_cent(self):
        # A remainder that rounds to a $0.00 session budget can buy no review.
        cfg = base_config()
        tally, _ = simulate(cfg, neutral_signals(), remaining=0.0016, n=2000)
        self.assertNotIn("accuracy-review", tally)
        tally, _ = simulate(cfg, neutral_signals(), remaining=0.5, n=2000)
        self.assertGreater(tally.get("accuracy-review", 0), 0)

    def test_systemic_fix_suppressed_when_no_backlog(self):
        cfg = base_config()  # systemic-fix enabled
        sig = neutral_signals()
        sig["open_backlog_items"] = 0
        tally, _ = simulate(cfg, sig, remaining=5.0, n=2000)
        self.assertNotIn("systemic-fix", tally)
        for m in ("polish", "new-entries", "accuracy-review"):
            self.assertGreater(tally.get(m, 0), 0)

    def test_systemic_fix_runs_when_backlog_present(self):
        cfg = base_config()
        sig = neutral_signals()
        sig["open_backlog_items"] = 3
        tally, _ = simulate(cfg, sig, remaining=5.0, n=2000)
        self.assertGreater(tally.get("systemic-fix", 0), 0)

    def test_select_backlog_item_picks_highest_priority_open_ready(self):
        queue = {"items": [
            {"id": "low", "priority": 9, "status": "open", "batch_ready": True},
            {"id": "experimental", "priority": 1, "status": "detector-experimental", "batch_ready": False},
            {"id": "top", "priority": 2, "status": "open", "batch_ready": True},
            {"id": "done", "priority": 1, "status": "resolved", "batch_ready": True},
        ]}
        self.assertEqual(rn.select_backlog_item(queue)["id"], "top")
        # Nothing open+ready -> None
        self.assertIsNone(rn.select_backlog_item({"items": [
            {"id": "x", "priority": 1, "status": "detector-experimental", "batch_ready": False},
        ]}))

    def test_select_backlog_item_skips_recently_exhausted(self):
        from datetime import date
        queue = {"items": [
            {"id": "exhausted", "priority": 1, "status": "open", "batch_ready": True,
             "scope_estimate": 0, "scope_measured_at": "2026-11-27"},
            {"id": "work", "priority": 5, "status": "open", "batch_ready": True,
             "scope_estimate": 9, "scope_measured_at": "2026-08-07"},
        ]}
        self.assertEqual(rn.select_backlog_item(queue, today=date(2026, 11, 28))["id"], "work")
        # After the recheck window the standing check is due again.
        self.assertEqual(rn.select_backlog_item(queue, today=date(2026, 12, 10))["id"], "exhausted")
        # When only exhausted items remain, still return one.
        only = {"items": [queue["items"][0]]}
        self.assertEqual(rn.select_backlog_item(only, today=date(2026, 11, 28))["id"], "exhausted")

    def test_budget_suppression_blocks_accuracy_review(self):
        cfg = base_config()
        tally, _ = simulate(cfg, neutral_signals(), remaining=0.0, n=2000)
        self.assertNotIn("accuracy-review", tally)
        for m in ("polish", "new-entries", "systemic-fix"):
            self.assertGreater(tally.get(m, 0), 0)

    def test_anti_repeat_no_back_to_back_heavy_mode(self):
        cfg = base_config(enabled=["new-entries", "wiki"])
        cfg["weights"] = {**cfg["weights"], "new-entries": 0.5, "wiki": 0.5}
        state = fresh_state()
        sig = neutral_signals()
        sig["unharvested_observations"] = 45  # wiki triggered, so both eligible
        sig["days_since_wiki"] = 10.0
        mult, _ = rn.compute_multipliers(sig, cfg, remaining=5.0)
        picks = []
        for _ in range(200):
            choice, debt, *_ = rn.select_mode(cfg, state, mult)
            state["debt"] = debt
            state["last_run_mode"] = choice
            picks.append(choice)
        self.assertFalse(
            any(picks[i] == "new-entries" and picks[i + 1] == "new-entries"
                for i in range(len(picks) - 1)),
            "new-entries was selected twice in a row",
        )
        self.assertIn("new-entries", picks)


class TestNudges(unittest.TestCase):
    def test_multiplier_clamped_to_max(self):
        cfg = base_config()
        cfg["nudges"]["max_multiplier"] = 1.2
        sig = neutral_signals()
        sig["seen_in_entry_count"] = 999
        sig["candidate_count"] = 99999
        mult, _ = rn.compute_multipliers(sig, cfg, remaining=5.0)
        self.assertEqual(mult["new-entries"], 1.2)

    def test_candidates_low_downnudges_new_entries(self):
        cfg = base_config()
        sig = neutral_signals()
        sig["candidate_count"] = 10  # below low threshold (60)
        mult, reasons = rn.compute_multipliers(sig, cfg, remaining=5.0)
        self.assertLess(mult["new-entries"], 1.0)
        self.assertTrue(any("candidates low" in r for r in reasons["new-entries"]))

    def test_candidates_mode_suppressed_when_queue_stocked(self):
        cfg = base_config()
        sig = neutral_signals()
        sig["candidate_count"] = 500  # above restock threshold (200)
        tally, _ = simulate(cfg, sig, remaining=5.0, n=2000)
        self.assertNotIn("candidates", tally)
        for m in ("polish", "new-entries", "systemic-fix"):
            self.assertGreater(tally.get(m, 0), 0)

    def test_candidates_mode_runs_when_queue_below_restock(self):
        cfg = base_config()
        sig = neutral_signals()
        sig["candidate_count"] = 80  # below restock threshold, above low
        tally, _ = simulate(cfg, sig, remaining=5.0, n=2000)
        self.assertGreater(tally.get("candidates", 0), 0)

    def test_ezfurigana_candidates_do_not_stock_the_queue(self):
        cfg = base_config()
        sig = neutral_signals()
        sig["candidate_count"] = 650  # 520 of them from an ezFurigana report
        sig["candidate_own_count"] = 130
        tally, _ = simulate(cfg, sig, remaining=5.0, n=2000)
        self.assertGreater(tally.get("candidates", 0), 0)
        p = rn.build_params("candidates", sig, cfg, remaining=5.0)
        self.assertEqual(p["approx_new"], 80)

    def test_ezfurigana_rows_waiting_keep_candidates_eligible(self):
        cfg = base_config()
        sig = neutral_signals()
        sig["candidate_count"] = sig["candidate_own_count"] = 500
        sig["ezfurigana_pending"] = 120
        mult, reasons = rn.compute_multipliers(sig, cfg, remaining=5.0)
        self.assertEqual(mult["candidates"], 1.0)
        self.assertTrue(any("ezFurigana" in r for r in reasons["candidates"]))
        p = rn.build_params("candidates", sig, cfg, remaining=5.0)
        self.assertEqual(p["ezfurigana_pending"], 120)

    def test_candidates_mode_boosted_when_queue_nearly_empty(self):
        cfg = base_config()
        sig = neutral_signals()
        sig["candidate_count"] = 20  # below low threshold (60)
        mult, reasons = rn.compute_multipliers(sig, cfg, remaining=5.0)
        self.assertEqual(mult["candidates"], 1.5)
        self.assertTrue(any("restock" in r for r in reasons["candidates"]))


class TestConjugationCheckTrigger(unittest.TestCase):
    def test_never_rotates_within_the_interval(self):
        cfg = base_config()
        tally, _ = simulate(cfg, neutral_signals(), remaining=5.0, n=3000)
        self.assertNotIn("conjugation-check", tally)

    def test_runs_after_three_days(self):
        cfg = base_config()
        sig = neutral_signals()
        sig["days_since_conjugation_check"] = 2.5
        mult, _ = rn.compute_multipliers(sig, cfg, remaining=5.0)
        self.assertEqual(mult["conjugation-check"], 0.0)
        sig["days_since_conjugation_check"] = 3.5
        mult, reasons = rn.compute_multipliers(sig, cfg, remaining=5.0)
        self.assertEqual(mult["conjugation-check"], 1.0)
        self.assertTrue(any("triggered" in r for r in reasons["conjugation-check"]))
        tally, _ = simulate(cfg, sig, remaining=5.0, n=20)
        self.assertGreater(tally.get("conjugation-check", 0), 0)

    def test_runs_without_budget_and_params_cap_spend(self):
        cfg = base_config()
        sig = neutral_signals()
        sig["days_since_conjugation_check"] = 3.0
        mult, _ = rn.compute_multipliers(sig, cfg, remaining=0.0)
        self.assertEqual(mult["conjugation-check"], 1.0)
        params = rn.build_params("conjugation-check", sig, cfg, remaining=0.0)
        self.assertEqual(params["openrouter_session_budget_usd"], 0.0)
        params = rn.build_params("conjugation-check", sig, cfg, remaining=9.0)
        self.assertEqual(params["openrouter_session_budget_usd"], 1.0)


class TestWikiTrigger(unittest.TestCase):
    def test_wiki_never_rotates_without_trigger(self):
        cfg = base_config()
        sig = neutral_signals()
        tally, _ = simulate(cfg, sig, remaining=5.0, n=3000)
        self.assertNotIn("wiki", tally)

    def test_wiki_runs_when_observations_pile_up(self):
        cfg = base_config()
        sig = neutral_signals()
        sig["unharvested_observations"] = 45
        sig["days_since_wiki"] = 10.0
        mult, reasons = rn.compute_multipliers(sig, cfg, remaining=5.0)
        self.assertEqual(mult["wiki"], 1.0)
        self.assertTrue(any("triggered" in r for r in reasons["wiki"]))
        tally, _ = simulate(cfg, sig, remaining=5.0, n=100)
        self.assertGreater(tally.get("wiki", 0), 0)
        # effective weight comes from the floor, so wiki stays a minority
        self.assertLess(tally["wiki"], tally["polish"])

    def test_wiki_not_retriggered_within_min_days(self):
        cfg = base_config()
        sig = neutral_signals()
        sig["unharvested_observations"] = 45
        sig["days_since_wiki"] = 2.0
        mult, _ = rn.compute_multipliers(sig, cfg, remaining=5.0)
        self.assertEqual(mult["wiki"], 0.0)

    def test_all_suppressed_falls_back_to_polish(self):
        cfg = base_config(enabled=["accuracy-review", "candidates", "polish"])
        sig = neutral_signals()
        sig["candidate_count"] = 500
        mult, _ = rn.compute_multipliers(sig, cfg, remaining=0.0)
        choice, *_ = rn.select_mode(cfg, fresh_state(), mult)
        self.assertEqual(choice, "polish")

    def test_days_since_mode_reads_history(self):
        st = fresh_state()
        st["history"] = [{"at": "2026-01-01T00:00:00+00:00", "mode": "wiki"},
                         {"at": "2026-01-02T00:00:00+00:00", "mode": "polish"}]
        self.assertGreater(rn.days_since_mode(st, "wiki"), 100)
        self.assertEqual(rn.days_since_mode(st, "systemic-fix"), 9999.0)


class TestForceAndParams(unittest.TestCase):
    def test_force_mode_does_not_mutate_debt(self):
        cfg = base_config()
        state = fresh_state()
        state["debt"] = {m: 1.234 for m in rn.ALL_MODES}
        mult, _ = rn.compute_multipliers(neutral_signals(), cfg, remaining=5.0)
        choice, debt, *_ = rn.select_mode(cfg, state, mult, forced="wiki")
        self.assertEqual(choice, "wiki")
        self.assertEqual(debt, state["debt"])  # unchanged

    def test_params_carry_session_budget_capped(self):
        cfg = base_config()
        cfg["openrouter"]["per_session_cap_usd"] = 1.5
        p = rn.build_params("accuracy-review", neutral_signals(), cfg, remaining=0.40)
        self.assertEqual(p["openrouter_session_budget_usd"], 0.40)
        p = rn.build_params("accuracy-review", neutral_signals(), cfg, remaining=4.0)
        self.assertEqual(p["openrouter_session_budget_usd"], 1.5)

    def test_params_candidates_scale_to_queue_deficit(self):
        cfg = base_config()
        sig = neutral_signals()
        sig["candidate_count"] = 20
        p = rn.build_params("candidates", sig, cfg, remaining=5.0)
        self.assertEqual(p["source"], "closure_and_brainstorm")
        # deficit 200+40-20 = 220, capped at 80
        self.assertEqual(p["approx_new"], 80)
        self.assertEqual(p["openrouter_session_budget_usd"], 0.5)
        sig["candidate_count"] = 195
        p = rn.build_params("candidates", sig, cfg, remaining=0.2)
        # deficit 45, floored at 40; the brainstorm budget follows what the day has left
        self.assertEqual(p["approx_new"], 45)
        self.assertEqual(p["openrouter_session_budget_usd"], 0.2)


class TestAccuracyAllowance(unittest.TestCase):
    def test_allowance_counts_only_accuracy_calls(self):
        cfg = base_config()
        ledger = {"calls": [{"mode": "accuracy-review", "est_usd": 4.0},
                            {"mode": "self-check", "est_usd": 0.3},
                            {"mode": "audio", "est_usd": 1.0},
                            {"mode": "accuracy-review", "est_usd": 3.5}]}
        self.assertAlmostEqual(rn.accuracy_remaining(cfg, ledger), 2.5)

    def test_spent_allowance_suppresses_accuracy_review(self):
        cfg = base_config()
        mult, reasons = rn.compute_multipliers(neutral_signals(), cfg, remaining=6.0,
                                               acc_remaining=0.2)
        self.assertEqual(mult["accuracy-review"], 0.0)
        self.assertTrue(any("allowance" in r for r in reasons["accuracy-review"]))

    def test_session_budget_capped_by_allowance(self):
        cfg = base_config()
        p = rn.build_params("accuracy-review", neutral_signals(), cfg, 9.0, acc_remaining=2.0)
        self.assertEqual(p["openrouter_session_budget_usd"], 2.0)
        p = rn.build_params("accuracy-review", neutral_signals(), cfg, 9.0, acc_remaining=10.0)
        self.assertEqual(p["openrouter_session_budget_usd"], 5.0)


class TestAudioMode(unittest.TestCase):
    def test_audio_suppressed_until_production_enabled(self):
        cfg = base_config()
        sig = neutral_signals()
        sig["audio_production_enabled"] = False
        mult, reasons = rn.compute_multipliers(sig, cfg, remaining=5.0)
        self.assertEqual(mult["audio"], 0.0)
        tally, _ = simulate(cfg, sig, remaining=5.0, n=200)
        self.assertNotIn("audio", tally)

    def test_audio_suppressed_when_budget_low(self):
        cfg = base_config()
        mult, _ = rn.compute_multipliers(neutral_signals(), cfg, remaining=0.3)
        self.assertEqual(mult["audio"], 0.0)

    def test_audio_gets_about_a_tenth_with_a_backlog(self):
        cfg = base_config()
        n = 2000
        tally, _ = simulate(cfg, neutral_signals(), remaining=5.0, n=n)
        self.assertAlmostEqual(tally["audio"] / n, 0.10, delta=0.03)

    def test_audio_suppressed_when_nothing_waits(self):
        cfg = base_config()
        sig = neutral_signals()
        sig["audio_backlog"] = 0
        sig["days_since_audio"] = 10.0
        mult, reasons = rn.compute_multipliers(sig, cfg, remaining=5.0)
        self.assertEqual(mult["audio"], 0.0)
        self.assertTrue(any("no examples" in r for r in reasons["audio"]))

    def test_small_backlog_waits_until_max_days(self):
        cfg = base_config()
        sig = neutral_signals()
        sig["audio_backlog"] = 40
        sig["days_since_audio"] = 1.0
        mult, _ = rn.compute_multipliers(sig, cfg, remaining=5.0)
        self.assertEqual(mult["audio"], 0.0)
        sig["days_since_audio"] = 3.5
        mult, _ = rn.compute_multipliers(sig, cfg, remaining=5.0)
        self.assertEqual(mult["audio"], 1.0)

    def test_large_backlog_doubles_audio(self):
        cfg = base_config()
        sig = neutral_signals()
        sig["audio_backlog"] = 2500
        mult, reasons = rn.compute_multipliers(sig, cfg, remaining=5.0)
        self.assertEqual(mult["audio"], 2.0)
        self.assertTrue(any("large backlog" in r for r in reasons["audio"]))

    def test_unknown_backlog_leaves_audio_on(self):
        cfg = base_config()
        sig = neutral_signals()
        sig["audio_backlog"] = None
        mult, _ = rn.compute_multipliers(sig, cfg, remaining=5.0)
        self.assertEqual(mult["audio"], 1.0)

    def test_audio_params_budget(self):
        cfg = base_config()
        self.assertEqual(rn.build_params("audio", neutral_signals(), cfg, 5.0)
                         ["openrouter_session_budget_usd"], 4.8)
        self.assertEqual(rn.build_params("audio", neutral_signals(), cfg, 1.1)
                         ["openrouter_session_budget_usd"], 1.1)



class TestExploreGroupsMode(unittest.TestCase):
    def test_runs_while_entries_wait_for_a_group(self):
        cfg = base_config()
        mult, reasons = rn.compute_multipliers(neutral_signals(), cfg, remaining=5.0)
        self.assertEqual(mult["explore-groups"], 1.0)
        self.assertTrue(any("20000 entries" in r for r in reasons["explore-groups"]))
        n = 2000
        tally, _ = simulate(cfg, neutral_signals(), remaining=5.0, n=n)
        self.assertAlmostEqual(tally["explore-groups"] / n, 0.12, delta=0.03)

    def test_sleeps_once_the_dictionary_is_grouped(self):
        cfg = base_config()
        sig = neutral_signals()
        sig["explore_ungrouped"] = 120
        mult, reasons = rn.compute_multipliers(sig, cfg, remaining=5.0)
        self.assertEqual(mult["explore-groups"], 0.0)
        tally, _ = simulate(cfg, sig, remaining=5.0, n=300)
        self.assertNotIn("explore-groups", tally)

    def test_needs_no_openrouter_budget(self):
        cfg = base_config()
        mult, _ = rn.compute_multipliers(neutral_signals(), cfg, remaining=0.0)
        self.assertEqual(mult["explore-groups"], 1.0)

    def test_unknown_count_leaves_the_mode_on(self):
        cfg = base_config()
        sig = neutral_signals()
        sig["explore_ungrouped"] = None
        mult, _ = rn.compute_multipliers(sig, cfg, remaining=5.0)
        self.assertEqual(mult["explore-groups"], 1.0)

    def test_params(self):
        p = rn.build_params("explore-groups", neutral_signals(), base_config(), 5.0)
        self.assertEqual(p, {"ungrouped": 20000, "approx_entries": 700})

    def test_ungrouped_counts_index_entries_outside_every_group(self):
        import json as _json
        import tempfile
        saved = rn.EXPLORE_GROUPS
        with tempfile.TemporaryDirectory() as tmp:
            rn.EXPLORE_GROUPS = Path(tmp)
            (Path(tmp) / "weather.json").write_text(_json.dumps(
                {"tag": "weather", "groups": [{"id": "rain", "members": ["00001_a", "00002_b", "09999_gone"]}],
                 "leftover": ["00004_d"]}))
            try:
                index = [{"id": "00001_a"}, {"id": "00002_b"}, {"id": "00003_c"}, {"id": "00004_d"}]
                self.assertEqual(rn.explore_ungrouped(index), 1)
                self.assertIsNone(rn.explore_ungrouped([]))
            finally:
                rn.EXPLORE_GROUPS = saved


class TestIllustrationsMode(unittest.TestCase):
    def test_runs_at_about_its_weight(self):
        cfg = base_config()
        mult, reasons = rn.compute_multipliers(neutral_signals(), cfg, remaining=5.0)
        self.assertEqual(mult["illustrations"], 1.0)
        self.assertTrue(any("30 words queued" in r for r in reasons["illustrations"]))
        n = 2000
        tally, _ = simulate(cfg, neutral_signals(), remaining=5.0, n=n)
        self.assertAlmostEqual(tally["illustrations"] / n, 0.08 / 1.08, delta=0.03)

    def test_sleeps_without_the_drawing_tools(self):
        sig = neutral_signals()
        sig["illustration_tools"] = False
        mult, _ = rn.compute_multipliers(sig, base_config(), remaining=5.0)
        self.assertEqual(mult["illustrations"], 0.0)

    def test_pauses_while_too_many_wait_for_review_unless_a_redraw_is_asked(self):
        sig = neutral_signals()
        sig["illustrations_unreviewed"] = 40
        mult, reasons = rn.compute_multipliers(sig, base_config(), remaining=5.0)
        self.assertEqual(mult["illustrations"], 0.0)
        self.assertTrue(any("wait for Tom" in r for r in reasons["illustrations"]))
        sig["illustrations_revise"] = 1
        mult, _ = rn.compute_multipliers(sig, base_config(), remaining=5.0)
        self.assertEqual(mult["illustrations"], 1.0)

    def test_params(self):
        p = rn.build_params("illustrations", neutral_signals(), base_config(), 5.0)
        self.assertEqual(p, {"redraw": 0, "queued": 30, "unreviewed": 4, "drawings": 2})

    def test_signals_read_the_catalog_and_queue(self):
        sig = rn.illustration_signals()
        self.assertGreaterEqual(sig["illustrations_queued"], 0)
        self.assertIn("illustration_tools", sig)


if __name__ == "__main__":
    unittest.main()
