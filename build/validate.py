#!/usr/bin/env python3
"""
Validation script for je-dict-1 dictionary entries.

Validates all entry files against the JSON schema and checks additional
consistency rules (filename format, directory placement, ID uniqueness).

Modes:
    python3 build/validate.py                     # whole dictionary
    python3 build/validate.py --changed-only      # entry files changed vs origin/main
                                                  # (three-dot diff; falls back to HEAD~1)
    python3 build/validate.py --range 10000 10499
    python3 build/validate.py --id 00001_taberu   # or --id 00001

Ratchet (CI, for the entries a PR touches):
    python3 build/validate.py --changed-only --ratchet

``--ratchet`` adds ERRORS, for the entries being validated, for: missing/null
tags.politeness, missing/null tags.formality, missing tags.transitivity on
verb-godan/verb-ichidan entries, and kana-only furigana braces such as
``{かな}``; plus a WARNING when part_of_speech is not the canonical rendering of
tags.pos (see build/normalize_pos.py). Unbalanced or nested furigana braces are
always an ERROR (pre-existing cases are tolerated via
build/data/furigana_brace_baseline.json — regenerate with --write-brace-baseline
after repairs — except under --ratchet), and a pipe-less brace group containing
kanji (``{稀}``) is always a WARNING. Turn --ratchet on in CI only after the backfill sweeps
(build/backfill_register.py, build/fix_furigana_format.py) have been applied,
otherwise every touched legacy entry fails.

Bare kanji in ``headword`` (no ``{kanji|reading}`` wrapper at all) is always an
ERROR with no baseline: the dictionary-wide sweep (Cleanup P52 / Tooling 96)
brought the corpus to zero on 2026-09-06, so any occurrence is a new
regression, not settled debt.
"""

import json
import subprocess
import sys
import re
from collections import defaultdict
from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Optional

from path_utils import get_directory_range, get_entry_path
from japanese_utils import (
    hiragana_to_romaji, normalize_reading,
    is_valid_hiragana, contains_katakana
)
from constants import CROSS_REF_TYPES, LINK_OPEN, LINK_CLOSE, LINK_ARROW, LINK_COLON, NOENTRY


try:
    import jsonschema
    from jsonschema import Draft7Validator
except ImportError:
    print("Note: Installing required package 'jsonschema'...")
    import subprocess
    try:
        subprocess.check_call([sys.executable, '-m', 'pip', 'install', 'jsonschema>=4.0.0,<5.0.0', '-q'])
        import jsonschema
        from jsonschema import Draft7Validator
        print("Successfully installed jsonschema.")
    except subprocess.CalledProcessError:
        print("Error: Failed to install 'jsonschema'. Please install manually:")
        print("  pip install jsonschema")
        sys.exit(1)


@dataclass
class ValidationResult:
    """Result of validating all dictionary entries.

    Attributes:
        total_count: Total number of entry files found
        valid_count: Number of valid entries
        invalid_files: List of (file_path, error_list) for invalid files
        cross_ref_errors: List of (file_path, error_message) for cross-reference issues
        semantic_warnings: List of (file_path, warning_message) for semantic issues
        timestamp_warnings: List of (file_path, warning_message) for timestamp issues
        sense_number_errors: List of (file_path, error_message) for sense_numbers issues
        target_id_errors: List of (file_path, error_message) for stale target_id references
        hardenable_warnings: List of (file_path, warning_message) for refs that could be hardened
        katakana_reading_errors: List of (file_path, error_message) for readings containing katakana
        word_link_errors: List of (file_path, error_message) for links pointing at non-existent entries
        word_link_warnings: List of (file_path, warning_message) for word link format issues
        pos_consistency_warnings: List of (file_path, warning_message) for part_of_speech vs tags.pos mismatches
        pos_empty_count: Number of entries with empty tags.pos
        entry_warnings: List of (file_path, warning_message) for furigana-brace
            warnings and, with --ratchet, part_of_speech rendering warnings
    """
    total_count: int = 0
    valid_count: int = 0
    invalid_files: list[tuple[Path, list[str]]] = field(default_factory=list)
    cross_ref_errors: list[tuple[Path, str]] = field(default_factory=list)
    semantic_warnings: list[tuple[Path, str]] = field(default_factory=list)
    timestamp_warnings: list[tuple[Path, str]] = field(default_factory=list)
    sense_number_errors: list[tuple[Path, str]] = field(default_factory=list)
    target_id_errors: list[tuple[Path, str]] = field(default_factory=list)
    hardenable_warnings: list[tuple[Path, str]] = field(default_factory=list)
    katakana_reading_errors: list[tuple[Path, str]] = field(default_factory=list)
    word_link_errors: list[tuple[Path, str]] = field(default_factory=list)
    word_link_warnings: list[tuple[Path, str]] = field(default_factory=list)
    pos_consistency_warnings: list[tuple[Path, str]] = field(default_factory=list)
    pos_empty_count: int = 0
    entry_warnings: list[tuple[Path, str]] = field(default_factory=list)


def load_schema(schema_path: Path) -> dict:
    """Load the JSON schema."""
    with open(schema_path, 'r', encoding='utf-8') as f:
        return json.load(f)


# --- U+FFFD mojibake guard -------------------------------------------------
# Hard regression guard against the 2026-06 batch-creation corruption episode
# (see build/check_mojibake.py and planning/wiki/ideas/tooling-backlog.md #16).
# Any entry whose text carries a U+FFFD replacement character is a hard error so
# CI rejects reintroduction of the corruption. MOJIBAKE_ALLOWLIST holds entry IDs
# that are knowingly, temporarily exempt (e.g. a handful escalated to the curator
# because their original character was genuinely unrecoverable). Keep it empty
# whenever possible.
REPLACEMENT_CHAR = '�'
MOJIBAKE_ALLOWLIST: set[str] = set()


def _walk_strings(obj, prefix=""):
    """Yield (field_path, string) for every string value in a nested structure."""
    if isinstance(obj, str):
        yield prefix or "(root)", obj
    elif isinstance(obj, dict):
        for k, v in obj.items():
            child = f"{prefix}.{k}" if prefix else str(k)
            yield from _walk_strings(v, child)
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from _walk_strings(v, f"{prefix}[{i}]")


def find_mojibake_errors(entry: dict) -> list[str]:
    """Return an error per field containing a U+FFFD replacement character.

    Returns [] for allow-listed entry IDs so the guard can stay green while a
    small number of genuinely-ambiguous corruptions await curator review.
    """
    if not isinstance(entry, dict):
        return []
    if entry.get('id') in MOJIBAKE_ALLOWLIST:
        return []
    errors = []
    for field_path, text in _walk_strings(entry):
        if REPLACEMENT_CHAR in text:
            count = text.count(REPLACEMENT_CHAR)
            errors.append(
                f"U+FFFD mojibake: {count} replacement char(s) in field '{field_path}' "
                f"(corrupted text — reconstruct via build/check_mojibake.py)"
            )
    return errors


# --- Furigana brace integrity and per-entry ratchets ---------------------------
# Unbalanced `{`/`}` and nested groups (`{{誇|ほこ}}り`, `{お{正月|しょうがつ}}`) render as
# visible junk on the site, so they are hard errors. Legacy cases that predate
# the check are tolerated through build/data/furigana_brace_baseline.json
# (entry id -> the field paths that were already broken), regenerated with
# `python3 build/validate.py --write-brace-baseline` — run that after a repair
# sweep (build/fix_furigana_format.py --apply fixes the nested class; the
# unbalanced class needs hand repair) so the tolerated set only ever shrinks.
# The baseline is ignored under --ratchet: a PR that touches one of these
# entries must repair it.
FURIGANA_BRACE_BASELINE = Path(__file__).resolve().parent / 'data' / 'furigana_brace_baseline.json'
FURIGANA_BRACE_BASELINE_DATA: Optional[dict] = None   # lazily loaded {id: [field paths]}

# Set from --ratchet in main(); read by validate_entry_file() and the warning
# collectors so every validation mode honours the flag.
RATCHET = False

KANA_ONLY_BRACE_RE = re.compile(r'\{([ぁ-ゟ゠-ヿゝゞヽヾ]+)(?:\|[^{}]*)?\}')
NO_PIPE_BRACE_RE = re.compile(r'\{([^{}|]*)\}')
KANJI_CHAR_RE = re.compile(r'[一-鿿㐀-䶿豈-﫿]')
VERB_POS_NEEDING_TRANSITIVITY = {'verb-godan', 'verb-ichidan'}


def _entry_text_fields(entry: dict):
    """(field_path, text) for every string outside metadata (ids never carry braces)."""
    if not isinstance(entry, dict):
        return
    for key, value in entry.items():
        if key == 'metadata':
            continue
        yield from _walk_strings(value, str(key))


def load_brace_baseline() -> dict:
    """{entry id: [field paths]} tolerated by the full run (cached; {} if absent)."""
    global FURIGANA_BRACE_BASELINE_DATA
    if FURIGANA_BRACE_BASELINE_DATA is None:
        try:
            with open(FURIGANA_BRACE_BASELINE, 'r', encoding='utf-8') as f:
                FURIGANA_BRACE_BASELINE_DATA = (json.load(f) or {}).get('entries', {})
        except (OSError, json.JSONDecodeError):
            FURIGANA_BRACE_BASELINE_DATA = {}
    return FURIGANA_BRACE_BASELINE_DATA


def collect_brace_problems(entries_dir: Path) -> dict:
    """Map entry id -> sorted field paths with unbalanced/nested braces."""
    out = {}
    for file_path in sorted(entries_dir.glob('**/*.json')):
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                entry = json.load(f)
        except (OSError, json.JSONDecodeError):
            continue
        fields = sorted(fp for fp, text in _entry_text_fields(entry) if furigana_brace_problem(text))
        if fields:
            out[entry.get('id', file_path.stem)] = fields
    return out


def write_brace_baseline(project_root: Path, baseline_path: Path = None) -> int:
    """Regenerate the furigana-brace baseline from the current entries."""
    baseline_path = baseline_path or FURIGANA_BRACE_BASELINE
    data = collect_brace_problems(project_root / 'entries')
    payload = {
        "_comment": (
            "Ratchet baseline for malformed furigana braces (unbalanced or nested "
            "{...} groups). Maps entry id -> the field paths that were already broken "
            "when generated; `python3 build/validate.py` tolerates exactly these and "
            "fails on any other, and `--ratchet` tolerates none. Regenerate after a "
            "repair sweep (build/fix_furigana_format.py --apply, then hand repairs): "
            "python3 build/validate.py --write-brace-baseline"
        ),
        "generated": datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
        "entries": data,
    }
    baseline_path.parent.mkdir(parents=True, exist_ok=True)
    with open(baseline_path, 'w', encoding='utf-8') as f:
        json.dump(payload, f, ensure_ascii=False, indent=2, sort_keys=True)
        f.write('\n')
    print(f"Wrote {baseline_path}: {len(data)} entries, "
          f"{sum(len(v) for v in data.values())} tolerated broken field(s).")
    return 0


def furigana_brace_problem(text: str) -> Optional[str]:
    """'unbalanced' when the counts differ, a '}' has no opener or a '{' is never
    closed; 'nested' when a '{' opens inside an open brace group; else None."""
    if text.count('{') != text.count('}'):
        return 'unbalanced'
    depth = 0
    for ch in text:
        if ch == '{':
            depth += 1
            if depth > 1:
                return 'nested'
        elif ch == '}':
            depth -= 1
            if depth < 0:
                return 'unbalanced'
    return 'unbalanced' if depth else None


def find_furigana_brace_errors(entry: dict, ignore_allowlist: bool = False) -> list[str]:
    """Errors for unbalanced or nested `{...}` groups in any text field.

    Fields baselined in build/data/furigana_brace_baseline.json are tolerated
    (also under --ratchet since 2026-09-02: mechanical sweeps touch every
    entry, so "touched means repaired" would block them; the 36 baselined
    entries are backlog item furigana-unbalanced-braces) unless
    ignore_allowlist is set.
    """
    if not isinstance(entry, dict):
        return []
    tolerated = set() if ignore_allowlist else set(load_brace_baseline().get(entry.get('id'), []))
    errors = []
    for field_path, text in _entry_text_fields(entry):
        if field_path in tolerated:
            continue
        problem = furigana_brace_problem(text)
        if problem == 'unbalanced':
            errors.append(
                f"Unbalanced furigana braces in '{field_path}': {text.count('{')} '{{' vs "
                f"{text.count('}')} '}}' (renders as visible junk; repair the wrapper by hand)"
            )
        elif problem == 'nested':
            errors.append(
                f"Nested furigana braces in '{field_path}' (a '{{' opens inside another group, "
                f"e.g. {{{{X|y}}}} or {{あご{{ひも}}}}; renders wrong — unnest by hand)"
            )
    return errors


_FURIGANA_GROUP_RE = re.compile(r'\{([^{}|]+)\|([^{}]*)\}')
_LATIN_RE = re.compile(r'[A-Za-zＡ-Ｚａ-ｚ]')


def find_latin_furigana_errors(entry: dict) -> list[str]:
    """Error if a furigana reading `{漢字|...}` contains a Latin letter.

    A reading is kana; a Latin letter there is a typo or romaji left in by
    mistake (eight such defects were fixed dictionary-wide on 2026-07-28, and
    the corpus has had none since). Hard error, no baseline.
    """
    if not isinstance(entry, dict):
        return []
    errors = []
    for field_path, text in _entry_text_fields(entry):
        for m in _FURIGANA_GROUP_RE.finditer(text):
            if _LATIN_RE.search(m.group(2)):
                errors.append(f"Latin letter in furigana reading in '{field_path}': {m.group(0)}")
    return errors


_DIGITS_ONLY_RE = re.compile(r'[0-9０-９]+')


def find_digit_furigana_errors(entry: dict) -> list[str]:
    """Error if a furigana group's base is digits alone ({3|さん}, {100|ひゃく}).

    Ruling 2026-10-23 (entry-guidelines, Furigana): a bare digit never carries
    furigana; write 3, 100%. A group that fuses a number and its counter into
    one word ({3日|みっか}, {2人|ふたり}) is the house form and passes. The last
    15 digit-only groups were stripped on 2026-12-17. Hard error, no baseline.
    """
    if not isinstance(entry, dict):
        return []
    errors = []
    for field_path, text in _entry_text_fields(entry):
        for m in _FURIGANA_GROUP_RE.finditer(text):
            if _DIGITS_ONLY_RE.fullmatch(m.group(1)):
                errors.append(f"Furigana on bare digits in '{field_path}': {m.group(0)} "
                              f"(write the digits plainly: {m.group(1)})")
    return errors


_FULLWIDTH_ALNUM_RE = re.compile(r'[０-９Ａ-Ｚａ-ｚ]+')


def find_fullwidth_alnum_errors(entry: dict) -> list[str]:
    """Error if any text field holds full-width digits or Latin letters (３月, ＰＲ).

    House style since 2026-10-23 (Tom's ruling): numerals and Latin letters are
    half-width everywhere (3月, 8GB, 自己PR), as 1,544 example sentences already
    were when the last 52 full-width ones were converted. Hard error, no baseline.
    """
    if not isinstance(entry, dict):
        return []
    errors = []
    for field_path, text in _entry_text_fields(entry):
        for m in _FULLWIDTH_ALNUM_RE.finditer(text):
            half = m.group(0).translate({c: c - 0xFEE0 for c in range(0xFF10, 0xFF5B)})
            errors.append(f"Full-width digits or letters in '{field_path}': {m.group(0)} "
                          f"(write them half-width: {half})")
    return errors


def find_bare_kanji_headword_errors(entry: dict) -> list[str]:
    """Error if `headword` contains kanji with no furigana brace at all.

    `headword` renders as the page's <h1>, the same as every other
    Japanese-bearing field, but carried no format constraint until the
    dictionary-wide sweep (Cleanup P52 / Tooling 96) reached zero bare-kanji
    headwords on 2026-09-06. The corpus is fully clean, so this is a hard
    error with no baseline: any bare kanji here is a new regression.
    """
    if not isinstance(entry, dict):
        return []
    headword = entry.get('headword', '')
    if not isinstance(headword, str) or not headword:
        return []
    stripped = re.sub(r'\{[^{}]*\}', '', headword)
    if KANJI_CHAR_RE.search(stripped):
        return [
            f"Bare kanji in 'headword': {headword!r} has no furigana "
            f"(wrap with {{kanji|reading}})"
        ]
    return []


def find_bare_kanji_explanation_errors(entry: dict) -> list[str]:
    """Error if a `definitions[].explanation` contains kanji outside furigana or a link.

    The explanation is shown on the entry page under each gloss. The cleanup
    sweep (backlog item definition-explanation-bare-kanji, 2026-12-13 to
    2026-12-15) brought the dictionary to zero, so any bare kanji here is a new
    regression: wrap it as {漢字|かんじ} (the inline linker leaves links alone).
    """
    if not isinstance(entry, dict):
        return []
    errors = []
    for i, d in enumerate(entry.get('definitions') or []):
        text = d.get('explanation') if isinstance(d, dict) else None
        if not isinstance(text, str):
            continue
        stripped = re.sub(r'\{[^{}]*\}|⟦[^⟧]*⟧', '', text)
        m = KANJI_CHAR_RE.search(stripped)
        if m:
            errors.append(
                f"Bare kanji in 'definitions[{i}].explanation': {m.group(0)!r} has no furigana "
                f"(wrap with {{kanji|reading}})"
            )
    return errors


def find_furigana_brace_warnings(entry: dict) -> list[str]:
    """Warnings for a pipe-less brace group that contains kanji, e.g. `{稀}`."""
    warnings = []
    for field_path, text in _entry_text_fields(entry):
        if furigana_brace_problem(text):
            continue
        for m in NO_PIPE_BRACE_RE.finditer(text):
            if KANJI_CHAR_RE.search(m.group(1)):
                warnings.append(
                    f"Brace group without a reading in '{field_path}': {m.group(0)} "
                    f"(furigana needs {{kanji|reading}})"
                )
    return warnings


# Ratchet baseline: entries that already failed a ratchet check when the
# check was introduced (2026-09-02: 828 formality and 78 politeness hold-outs
# whose notes mention register, 33 godan/ichidan verbs without transitivity).
# The gate tolerates those exact (entry, check) pairs so a mass mechanical
# sweep does not have to fix 950 judgment items first; anything new fails.
# `python3 build/validate.py --write-ratchet-baseline` regenerates it from the
# current dictionary — run it only right after a sweep, never to silence a
# regression; entries fixed by hand simply stop matching and can stay listed.
RATCHET_BASELINE = Path(__file__).resolve().parent / 'data' / 'ratchet_baseline.json'
RATCHET_BASELINE_DATA: Optional[dict] = None


def load_ratchet_baseline() -> dict:
    global RATCHET_BASELINE_DATA
    if RATCHET_BASELINE_DATA is None:
        try:
            with open(RATCHET_BASELINE, 'r', encoding='utf-8') as f:
                RATCHET_BASELINE_DATA = (json.load(f) or {}).get('entries', {})
        except (FileNotFoundError, json.JSONDecodeError):
            RATCHET_BASELINE_DATA = {}
    return RATCHET_BASELINE_DATA


def find_ratchet_problems(entry: dict) -> list[tuple[str, str]]:
    """(check, message) pairs for the --ratchet checks, baseline ignored."""
    if not isinstance(entry, dict):
        return []
    problems = []
    tags = ((entry.get('metadata') or {}).get('tags') or {})
    if tags.get('politeness') is None:
        problems.append(('politeness', "tags.politeness is missing/null (set it; 'plain' for ordinary words — "
                         "see build/backfill_register.py)"))
    if tags.get('formality') is None:
        problems.append(('formality', "tags.formality is missing/null (set it; 'neutral' for ordinary words — "
                         "see build/backfill_register.py)"))
    pos = set(tags.get('pos') or [])
    if pos & VERB_POS_NEEDING_TRANSITIVITY and tags.get('transitivity') is None:
        problems.append(('transitivity', "tags.transitivity is missing on a godan/ichidan verb "
                         "(transitive / intransitive / both)"))
    for field_path, text in _entry_text_fields(entry):
        if furigana_brace_problem(text):
            continue
        for m in KANA_ONLY_BRACE_RE.finditer(text):
            problems.append(('kana-brace',
                f"Kana-only furigana braces in '{field_path}': {m.group(0)} "
                f"(braces are for kanji only — write {m.group(1)} plainly; "
                f"see build/fix_furigana_format.py)"))
    return problems


def find_ratchet_errors(entry: dict) -> list[str]:
    """--ratchet ERRORS: register tags, verb transitivity, kana-only braces,
    minus the (entry, check) pairs tolerated by the ratchet baseline."""
    problems = find_ratchet_problems(entry)
    if not problems:
        return []
    tolerated = set(load_ratchet_baseline().get(str((entry or {}).get('id', '')), []))
    return [msg for check, msg in problems if check not in tolerated]


def write_ratchet_baseline(entries_dir: Path, baseline_path: Optional[Path] = None) -> int:
    """Regenerate the ratchet baseline from every entry that currently fails a check."""
    baseline_path = baseline_path or RATCHET_BASELINE
    entries: dict = {}
    for path in sorted(entries_dir.glob('*/*.json')):
        try:
            with open(path, 'r', encoding='utf-8') as f:
                entry = json.load(f)
        except (json.JSONDecodeError, OSError):
            continue
        checks = sorted({check for check, _ in find_ratchet_problems(entry)})
        if checks:
            entries[str(entry.get('id') or path.stem)] = checks
    payload = {
        "_doc": ("Entries tolerated by `validate.py --ratchet`, with the checks each one fails. "
                 "Generated by `python3 build/validate.py --write-ratchet-baseline`; regenerate only "
                 "right after a mechanical sweep. Anything not listed here fails the gate."),
        "generated": datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
        "entries": entries,
    }
    with open(baseline_path, 'w', encoding='utf-8') as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)
        f.write('\n')
    print(f"Wrote {baseline_path}: {len(entries)} entries tolerated by --ratchet.")
    return len(entries)


def find_ratchet_warnings(entry: dict) -> list[str]:
    """--ratchet WARNING: part_of_speech is not the canonical rendering of tags.pos."""
    if not isinstance(entry, dict):
        return []
    try:
        from normalize_pos import classify
    except Exception:  # keep the validator usable even if the helper is absent
        return []
    result = classify(entry)
    if result['status'] in ('canonical', 'no-pos-tags'):
        return []
    if result['status'] == 'rewrite':
        return [f"part_of_speech {result['current']!r} is not the canonical rendering of tags.pos "
                f"(expected {result['canonical']!r}; python3 build/normalize_pos.py --ids <id> --apply)"]
    return [f"part_of_speech {result['current']!r} disagrees with tags "
            f"({result['reason']}); reconcile by hand"]


def entry_warnings(entry: dict) -> list[str]:
    """Non-fatal per-entry notes: brace warnings always, ratchet warnings with --ratchet."""
    if entry is None:
        return []
    warnings = find_furigana_brace_warnings(entry)
    if RATCHET:
        warnings.extend(find_ratchet_warnings(entry))
    return warnings


def validate_cross_ref_types_sync(schema: dict) -> list[str]:
    """
    Validate that CROSS_REF_TYPES in constants.py matches the enum in schema.json.

    This ensures the Python constants and JSON schema stay in sync.

    Args:
        schema: The loaded JSON schema

    Returns:
        List of error messages (empty if in sync)
    """
    errors = []

    # Extract enum from schema
    try:
        cross_refs_items = schema['properties']['cross_references']['items']
        # items is an object type with a type property containing the enum
        if cross_refs_items.get('type') == 'object':
            schema_types = cross_refs_items['properties']['type']['enum']
        else:
            errors.append("Could not find cross-reference type enum in schema")
            return errors
    except (KeyError, TypeError) as e:
        errors.append(f"Error parsing schema for cross-reference types: {e}")
        return errors

    # Compare with CROSS_REF_TYPES from constants.py
    python_types = set(CROSS_REF_TYPES)
    json_types = set(schema_types)

    missing_in_schema = python_types - json_types
    missing_in_python = json_types - python_types

    if missing_in_schema:
        errors.append(
            f"CROSS_REF_TYPES in constants.py has types not in schema.json: {sorted(missing_in_schema)}"
        )
    if missing_in_python:
        errors.append(
            f"schema.json has cross-reference types not in constants.py: {sorted(missing_in_python)}"
        )

    return errors


def id_romaji_matches(id_romaji: str, reading: str) -> bool:
    """True when the romaji in an entry ID matches the entry's reading.

    One allowance (2026-11-09, backlog item reading-missing-suru): a する verb
    whose ID was minted from the reading without する (18776_keishi for
    軽視する) keeps its ID, since IDs are live URLs, while its reading gains
    the する; the ID romaji may therefore lack the final "suru".
    """
    expected = hiragana_to_romaji(normalize_reading(reading))
    if id_romaji == expected:
        return True
    return (normalize_reading(reading).endswith("する")
            and expected.endswith("suru")
            and id_romaji == expected[:-len("suru")])


def validate_entry_file(file_path: Path, schema: dict, all_ids: set, validator: Draft7Validator = None) -> tuple[list[str], dict | None]:
    """
    Validate a single entry file.

    Args:
        file_path: Path to the entry file.
        schema: The JSON schema dict.
        all_ids: Set of all entry IDs seen so far (for uniqueness checking).
        validator: Pre-created Draft7Validator instance (optional, for performance).
                   If not provided, a new validator will be created.

    Returns a tuple of (error_messages, entry_data).
    If validation fails, entry_data may be None (for JSON errors) or the partial entry.
    """
    errors = []

    # Load the entry
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            entry = json.load(f)
    except json.JSONDecodeError as e:
        return [f"Invalid JSON: {e}"], None

    # Hard guard: reject any U+FFFD mojibake corruption. Checked before schema
    # validation so the corruption is always reported, even if the entry also
    # has an unrelated schema error.
    errors.extend(find_mojibake_errors(entry))
    # Broken furigana braces are always errors (legacy cases allow-listed
    # except under --ratchet); the register/transitivity/kana-brace ratchets
    # only fire with --ratchet.
    errors.extend(find_furigana_brace_errors(entry))
    errors.extend(find_bare_kanji_headword_errors(entry))
    errors.extend(find_bare_kanji_explanation_errors(entry))
    errors.extend(find_latin_furigana_errors(entry))
    errors.extend(find_digit_furigana_errors(entry))
    errors.extend(find_fullwidth_alnum_errors(entry))
    if RATCHET:
        errors.extend(find_ratchet_errors(entry))

    # Validate against schema - reuse validator if provided
    if validator is None:
        validator = Draft7Validator(schema)
    schema_errors = list(validator.iter_errors(entry))
    for error in schema_errors:
        path = ' -> '.join(str(p) for p in error.absolute_path) if error.absolute_path else 'root'
        errors.append(f"Schema error at {path}: {error.message}")

    # If schema validation failed, skip additional checks
    if schema_errors:
        return errors, None

    # Check ID uniqueness
    entry_id = entry['id']
    if entry_id in all_ids:
        errors.append(f"Duplicate ID: {entry_id}")
    all_ids.add(entry_id)

    # Check filename matches ID
    expected_filename = f"{entry_id}.json"
    if file_path.name != expected_filename:
        errors.append(f"Filename mismatch: expected {expected_filename}, got {file_path.name}")

    # Check directory structure: entries/{range}/{id}.json
    # New format: entry ID is 00000_romaji, directory is based on numeric range
    expected_range_dir = get_directory_range(entry_id)
    actual_range_dir = file_path.parent.name

    if expected_range_dir and actual_range_dir != expected_range_dir:
        errors.append(f"Directory mismatch: entry '{entry_id}' should be in '{expected_range_dir}/', not '{actual_range_dir}/'")

    # Check ID format and romanization matches reading
    # New format: 00000_romaji or 00000_romaji_suffix (for homophones)
    reading = entry['reading']
    id_parts = entry_id.split('_')
    if len(id_parts) >= 2:
        id_number = id_parts[0]
        id_romaji = id_parts[1]  # Base romanization (suffix ignored for matching)

        # Validate number format
        if not id_number.isdigit() or len(id_number) != 5:
            errors.append(f"ID number format error: '{id_number}' should be 5 digits")

        # Validate romanization matches reading (base romaji only, suffix is for disambiguation)
        # Normalize reading first (converts katakana to hiragana if needed)
        normalized_reading = normalize_reading(reading)
        expected_romaji = hiragana_to_romaji(normalized_reading)
        if not id_romaji_matches(id_romaji, reading):
            errors.append(f"ID romanization mismatch: '{id_romaji}' doesn't match reading '{reading}' (expected '{expected_romaji}')")
    else:
        errors.append(f"ID format error: expected '00000_romaji' or '00000_romaji_suffix', got '{entry_id}'")

    return errors, entry


def check_for_duplicates(entries_data: list[tuple[Path, dict]]) -> list[tuple[Path, str]]:
    """
    Check for duplicate entries (same reading AND same headword).
    Entries with same reading but different headwords (homophones) are allowed.
    Returns a list of (file_path, error_message) for duplicates.
    """
    # Group entries by reading
    by_reading = {}
    for file_path, entry in entries_data:
        reading = entry.get('reading', '')
        headword = entry.get('headword', '')
        key = (reading, headword)
        if key not in by_reading:
            by_reading[key] = []
        by_reading[key].append(file_path)

    # Find duplicates (same reading AND headword)
    duplicates = []
    for (reading, headword), files in by_reading.items():
        if len(files) > 1:
            # Report all but the first as duplicates
            for dup_file in files[1:]:
                duplicates.append((
                    dup_file,
                    f"Duplicate entry: reading '{reading}' with headword '{headword}' already exists in {files[0]}"
                ))

    return duplicates


def check_katakana_readings(entries_data: list[tuple[Path, dict]]) -> list[tuple[Path, str]]:
    """
    Check that entry readings are in hiragana, not katakana.

    Readings should always be in hiragana. Katakana readings cause duplicate
    entries and inconsistency issues.

    Returns a list of (file_path, error_message) for entries with katakana readings.
    """
    errors = []

    for file_path, entry in entries_data:
        reading = entry.get('reading', '')
        if contains_katakana(reading):
            errors.append((
                file_path,
                f"Reading '{reading}' contains katakana. Readings must be in hiragana only. "
                f"Write the reading in hiragana (a katakana headword keeps its katakana; only the reading changes)."
            ))

    return errors


# Regex patterns for word link validation
WORD_LINK_BLOCK_PATTERN = re.compile(r'⟦([^⟧]+)⟧')
WORD_LINK_INFO_PATTERN = re.compile(r'^(.+?)→(.+?)：(.+)$')


def infer_pos_tags(part_of_speech: str) -> set[str]:
    """
    Infer canonical tags.pos values from free-text part_of_speech.

    Maps the diverse free-text part_of_speech strings to the canonical
    tags.pos enum values defined in schema.json.

    Args:
        part_of_speech: Free-text part of speech string (e.g., "godan verb", "noun, suru-verb")

    Returns:
        Set of canonical tags.pos strings that should be present
    """
    pos_lower = part_of_speech.lower()

    tags = set()

    # Verb types (check specific types before generic "verb")
    if any(kw in pos_lower for kw in ['godan', 'verb-godan']):
        tags.add('verb-godan')
    if any(kw in pos_lower for kw in ['ichidan', 'verb-ichidan']):
        tags.add('verb-ichidan')
    if any(kw in pos_lower for kw in ['suru', 'する', 'verbal']):
        tags.add('verb-suru')
    if 'kuru' in pos_lower or 'くる' in pos_lower:
        tags.add('verb-kuru')
    if 'irregular' in pos_lower:
        tags.add('verb-irregular')

    # Adjective types
    if any(kw in pos_lower for kw in ['i-adjective', 'adjective-i', 'adjective (i']):
        tags.add('adjective-i')
    if any(kw in pos_lower for kw in ['na-adjective', 'adjective-na', 'adjective (na',
                                       'な-adjective', 'adjectival noun']):
        tags.add('adjective-na')
    if any(kw in pos_lower for kw in ['no-adjective', 'adjective-no', 'の-adjective',
                                       'adjective (no']):
        tags.add('adjective-no')
    if any(kw in pos_lower for kw in ['taru-adjective', 'adjective-taru', 'たる-adjective',
                                       'taru adjective']):
        tags.add('adjective-taru')

    # Noun (word boundary match to avoid matching "pronoun", "pre-noun", etc.)
    if re.search(r'(?<![a-z-])noun(?![a-z-])', pos_lower):
        tags.add('noun')

    # Adverb
    if 'adverb' in pos_lower:
        tags.add('adverb')

    # Particle
    if 'particle' in pos_lower:
        tags.add('particle')

    # Conjunction
    if 'conjunction' in pos_lower:
        tags.add('conjunction')

    # Interjection
    if 'interjection' in pos_lower:
        tags.add('interjection')

    # Pronoun
    if 'pronoun' in pos_lower:
        tags.add('pronoun')

    # Counter
    if 'counter' in pos_lower:
        tags.add('counter')

    # Prefix
    if 'prefix' in pos_lower:
        tags.add('prefix')

    # Suffix
    if 'suffix' in pos_lower:
        tags.add('suffix')

    # Expression (includes proverbs, idioms, grammar patterns)
    if any(kw in pos_lower for kw in ['expression', 'proverb', 'idiom', 'grammar pattern']):
        tags.add('expression')

    # Pre-noun adjectival (連体詞)
    if any(kw in pos_lower for kw in ['pre-noun adjectival', 'pre-noun adjective']):
        tags.add('pre-noun-adjectival')

    # Number
    if 'number' in pos_lower:
        tags.add('number')

    # Auxiliary
    if 'auxiliary' in pos_lower:
        tags.add('auxiliary')

    # Onomatopoeia / mimetic
    if any(kw in pos_lower for kw in ['onomatopoeia', 'mimetic']):
        tags.add('onomatopoeia')

    # Four-character idiom → expression (if not already)
    if 'four-character idiom' in pos_lower or 'yojijukugo' in pos_lower:
        tags.add('expression')

    return tags


def check_pos_consistency(entries_data: list[tuple[Path, dict]]) -> tuple[list[tuple[Path, str]], int]:
    """
    Check consistency between part_of_speech and metadata.tags.pos.

    When tags.pos is populated, verifies that it matches the inferred
    canonical pos tags from the free-text part_of_speech field.

    Args:
        entries_data: List of (file_path, entry_data) tuples

    Returns:
        Tuple of (warnings_list, empty_count)
        - warnings_list: (file_path, warning_message) for entries where tags.pos
          disagrees with part_of_speech
        - empty_count: Number of entries where tags.pos is empty
    """
    warnings = []
    empty_count = 0

    for file_path, entry in entries_data:
        part_of_speech = entry.get('part_of_speech', '')
        tags_pos = entry.get('metadata', {}).get('tags', {}).get('pos', [])

        if not tags_pos:
            empty_count += 1
            continue

        # Infer expected tags from part_of_speech
        inferred = infer_pos_tags(part_of_speech)
        actual = set(tags_pos)

        # Check for mismatches
        missing_in_tags = inferred - actual
        extra_in_tags = actual - inferred

        if missing_in_tags:
            warnings.append((
                file_path,
                f"tags.pos missing expected values for part_of_speech '{part_of_speech}': "
                f"{sorted(missing_in_tags)} (has: {sorted(actual)})"
            ))
        if extra_in_tags:
            warnings.append((
                file_path,
                f"tags.pos has values not implied by part_of_speech '{part_of_speech}': "
                f"{sorted(extra_in_tags)} (expected from part_of_speech: {sorted(inferred)})"
            ))

    return warnings, empty_count


def check_retired_entries(entries_data, project_root: Path) -> list:
    """Errors for build/data/retired_entries.json (written by retire_entry.py).

    An entry id that was retired or renamed is a redirect on the live site, so
    no entry file may carry that id again, and every redirect must resolve
    (following chains) to an entry that exists.
    """
    path = project_root / 'build' / 'data' / 'retired_entries.json'
    if not path.exists():
        return []
    try:
        retired = json.loads(path.read_text(encoding='utf-8'))
    except ValueError as e:
        return [(path, f"retired_entries.json is not valid JSON: {e}")]
    live = {entry.get('id'): fp for fp, entry in entries_data}
    errors = []
    for old, info in retired.items():
        if old in live:
            errors.append((live[old], f"Entry id '{old}' was retired ({info.get('kind', 'retired')} "
                                      f"→ {info.get('to')}) and must not be reused"))
        new, seen = info.get('to'), {old}
        while new in retired and new not in seen:
            seen.add(new)
            new = retired[new].get('to')
        if new not in live:
            errors.append((path, f"Retired id '{old}' redirects to '{new}', which does not exist"))
    return errors


def check_word_links(
    entries_data: list[tuple[Path, dict]], all_ids: set
) -> tuple[list[tuple[Path, str]], list[tuple[Path, str]]]:
    """
    Check word link markup in examples and notes for issues.

    Validates:
    - Balanced brackets (every ⟦ has matching ⟧)
    - Valid link format (surface→baseform：entry_id)
    - Entry existence (entry_id must be 'noentry' or a real entry ID)

    A link pointing at a non-existent entry ID is an **error**, not a warning:
    the renderer (html_utils.process_word_links) drops such a link silently, so
    it is invisible on the live site and can only be caught here. The corpus was
    swept clean of these on 2026-07-29, so this acts as a ratchet against new
    ones.

    Returns (errors, warnings) as lists of (file_path, message):
    errors are dead link targets; warnings are format/bracket problems.
    """
    errors = []
    warnings = []

    for file_path, entry in entries_data:
        entry_id = entry.get('id', '')

        # Collect all text fields to check
        texts_to_check = []

        # Check examples
        for ex in entry.get('examples', []):
            if ex.get('japanese'):
                texts_to_check.append(('example japanese', ex['japanese']))
            if ex.get('notes'):
                texts_to_check.append(('example notes', ex['notes']))

        # Check entry notes
        if entry.get('notes'):
            texts_to_check.append(('notes', entry['notes']))

        for field_name, text in texts_to_check:
            # Check for unbalanced brackets
            open_count = text.count(LINK_OPEN)
            close_count = text.count(LINK_CLOSE)
            if open_count != close_count:
                warnings.append((
                    file_path,
                    f"Unbalanced word link brackets in {field_name}: "
                    f"{open_count} open '⟦' vs {close_count} close '⟧'"
                ))
                continue

            # Check each link block
            for match in WORD_LINK_BLOCK_PATTERN.finditer(text):
                content = match.group(1)
                info_match = WORD_LINK_INFO_PATTERN.match(content)

                if not info_match:
                    warnings.append((
                        file_path,
                        f"Invalid word link format in {field_name}: '⟦{content}⟧' "
                        f"(expected: ⟦surface→baseform：entry_id⟧)"
                    ))
                    continue

                link_entry_id = info_match.group(3)

                # Dead target: the renderer would silently drop this link
                if link_entry_id != NOENTRY and link_entry_id not in all_ids:
                    errors.append((
                        file_path,
                        f"Word link references non-existent entry in {field_name}: "
                        f"'{link_entry_id}' (use 'noentry' if the word has no entry)"
                    ))

    return errors, warnings


def load_all_entry_ids(project_root: Path) -> set:
    """
    Collect every entry ID in the dictionary.

    Needed by the subset validation modes (--entry/--id/--changed-only/--range),
    which must check inline word links and cross-references against the whole
    dictionary rather than only the files they were asked to validate.
    """
    all_ids = set()
    for file_path in (project_root / 'entries').glob('**/*.json'):
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                all_ids.add(json.load(f).get('id', ''))
        except (json.JSONDecodeError, IOError):
            pass
    return all_ids


def validate_structured_cross_reference(ref: dict, entry_reading: str, entry_headword: str) -> list[str]:
    """
    Validate a structured cross-reference object.
    Returns a list of error messages (empty if valid).
    """
    errors = []

    # Check required fields
    if 'type' not in ref:
        errors.append("Missing 'type' in cross_reference")
    elif ref['type'] not in CROSS_REF_TYPES:
        errors.append(f"Invalid cross_reference type: '{ref['type']}' (must be one of: {', '.join(CROSS_REF_TYPES)})")

    if 'reading' not in ref:
        errors.append("Missing 'reading' in cross_reference")
    elif not is_valid_hiragana(ref['reading']):
        errors.append(f"Cross-reference reading must be hiragana: '{ref['reading']}'")
    else:
        # Check for self-reference
        ref_headword = ref.get('headword')
        if ref['reading'] == entry_reading:
            # Case 1: Both reading AND headword match - definite self-reference
            if ref_headword == entry_headword:
                errors.append(f"Self-reference not allowed: '{ref['reading']}' with headword '{ref_headword}'")
            # Case 2: Reading matches but cross-ref has no headword specified
            # This is a potential self-reference since it could resolve to this entry
            elif not ref_headword:
                errors.append(f"Potential self-reference: '{ref['reading']}' has no headword specified (could match this entry)")

    return errors


def check_sense_numbers(entries_data: list[tuple[Path, dict]]) -> list[tuple[Path, str]]:
    """
    Check that examples have valid sense_numbers.

    For entries with multiple definitions:
    - All examples must have non-empty sense_numbers arrays
    - Each sense_number must reference a valid definition sense_number

    Returns a list of (file_path, error_message) for issues found.
    """
    errors = []

    for file_path, entry in entries_data:
        definitions = entry.get('definitions', [])
        examples = entry.get('examples', [])

        # Skip entries with no definitions or no examples
        if not definitions or not examples:
            continue

        # Get the set of valid sense numbers from definitions
        valid_sense_numbers = {d.get('sense_number') for d in definitions if d.get('sense_number')}

        # Determine if this is a multi-sense entry
        is_multi_sense = len(definitions) > 1

        for example in examples:
            example_id = example.get('id', 'unknown')
            sense_numbers = example.get('sense_numbers', [])

            # Check for empty sense_numbers in multi-sense entries
            if is_multi_sense and not sense_numbers:
                errors.append((
                    file_path,
                    f"Example '{example_id}' has empty sense_numbers (required for multi-sense entries)"
                ))
                continue

            # Even for single-sense entries, if sense_numbers is provided but empty, warn
            if sense_numbers is not None and len(sense_numbers) == 0 and not is_multi_sense:
                # This is acceptable for single-sense entries, skip validation
                continue

            # Validate that each sense_number references a valid definition
            if sense_numbers:
                for sn in sense_numbers:
                    if sn not in valid_sense_numbers:
                        errors.append((
                            file_path,
                            f"Example '{example_id}' references invalid sense_number {sn} "
                            f"(valid sense numbers: {sorted(valid_sense_numbers)})"
                        ))

    return errors


def check_timestamps(entries_data: list[tuple[Path, dict]]) -> list[tuple[Path, str]]:
    """
    Check entry timestamps for issues.

    Detects:
    - Future timestamps (created or modified time is in the future)
    - Suspiciously round timestamps (exactly on the hour, likely hardcoded)

    Returns a list of (file_path, warning_message) for issues found.
    """
    now = datetime.now(timezone.utc)
    # Add 24-hour grace period to avoid CI clock drift issues
    grace_period = timedelta(hours=24)
    warnings = []

    for file_path, entry in entries_data:
        metadata = entry.get('metadata', {})
        created = metadata.get('created', '')
        modified = metadata.get('modified', '')

        for field_name, timestamp_str in [('created', created), ('modified', modified)]:
            if not timestamp_str:
                continue

            try:
                # Parse ISO timestamp
                dt = datetime.fromisoformat(timestamp_str.replace('Z', '+00:00'))
                # Handle timezone-naive datetimes (assume UTC)
                if dt.tzinfo is None:
                    dt = dt.replace(tzinfo=timezone.utc)

                # Check for future timestamp (with grace period for clock drift)
                if dt > now + grace_period:
                    warnings.append((
                        file_path,
                        f"Future timestamp in '{field_name}': {timestamp_str} is in the future"
                    ))

                # Check for suspiciously round timestamps (exactly on the hour with 00:00 seconds)
                # These are often hardcoded rather than generated dynamically
                if dt.minute == 0 and dt.second == 0:
                    warnings.append((
                        file_path,
                        f"Suspiciously round timestamp in '{field_name}': {timestamp_str} "
                        f"(exactly on the hour - may be hardcoded instead of using datetime.now())"
                    ))

            except (ValueError, AttributeError):
                warnings.append((
                    file_path,
                    f"Invalid timestamp format in '{field_name}': {timestamp_str}"
                ))

    return warnings


def check_cross_reference_semantics(entries_data: list[tuple[Path, dict]]) -> list[tuple[Path, str]]:
    """
    Check cross-references for semantic issues like homonym mismatches.

    This detects cases where:
    - A cross-reference specifies a headword
    - An entry with the same reading exists
    - But the existing entry has a DIFFERENT headword (wrong homonym)

    Returns a list of (file_path, warning_message) for issues found.
    """
    # Build reading-to-entries index
    reading_index: dict[str, list[dict]] = defaultdict(list)
    for _, entry in entries_data:
        reading = entry.get('reading', '')
        if reading:
            reading_index[reading].append({
                'id': entry.get('id', ''),
                'headword': entry.get('headword', ''),
                'gloss': entry.get('gloss', '')
            })

    warnings = []
    for file_path, entry in entries_data:
        cross_refs = entry.get('cross_references', [])
        for ref in cross_refs:
            if not isinstance(ref, dict):
                continue

            ref_reading = ref.get('reading', '')
            ref_headword = ref.get('headword', '')
            ref_label = ref.get('label', '')

            if not ref_reading or not ref_headword:
                continue

            # Skip check if target_id is set — headword is display-only
            if ref.get('target_id'):
                continue

            candidates = reading_index.get(ref_reading, [])
            if len(candidates) == 0:
                # No entry exists - this is fine, it's a forward reference
                continue

            # Check if any candidate matches the specified headword
            headword_match = any(c['headword'] == ref_headword for c in candidates)

            if not headword_match:
                # Homonym mismatch: entries exist with this reading but different headwords
                existing_headwords = [c['headword'] for c in candidates]
                existing_glosses = [c['gloss'] for c in candidates]
                label_info = f" ({ref_label})" if ref_label else ""
                warnings.append((
                    file_path,
                    f"Cross-reference homonym mismatch: reading '{ref_reading}' with headword "
                    f"'{ref_headword}'{label_info} not found. Existing entries: "
                    f"{', '.join(f'{hw} ({gl})' for hw, gl in zip(existing_headwords, existing_glosses))}"
                ))

    return warnings


def check_target_id_references(
    entries_data: list[tuple[Path, dict]],
    all_ids: set,
    project_root: Path
) -> tuple[list[tuple[Path, str]], list[tuple[Path, str]]]:
    """
    Check cross-references for target_id validity and hardenability.

    Returns:
        Tuple of (target_id_errors, hardenable_warnings)
        - target_id_errors: References with target_id pointing to non-existent entries
        - hardenable_warnings: References without target_id that could be hardened
    """
    # Build reading-to-entries index for resolution checking
    reading_index: dict[str, list[dict]] = defaultdict(list)
    for _, entry in entries_data:
        reading = entry.get('reading', '')
        if reading:
            reading_index[reading].append({
                'id': entry.get('id', ''),
                'headword': entry.get('headword', '')
            })

    target_id_errors = []
    hardenable_warnings = []

    for file_path, entry in entries_data:
        cross_refs = entry.get('cross_references', [])
        for ref in cross_refs:
            if not isinstance(ref, dict):
                continue

            target_id = ref.get('target_id')
            reading = ref.get('reading', '')
            ref_headword = ref.get('headword', '')

            if target_id:
                # Has target_id - verify it exists
                if target_id not in all_ids:
                    target_id_errors.append((
                        file_path,
                        f"Stale target_id: '{target_id}' does not exist. "
                        f"Reference to '{ref_headword or reading}' needs to be updated or target_id removed."
                    ))
            else:
                # No target_id - check if it could be hardened
                if not reading:
                    continue

                candidates = reading_index.get(reading, [])

                if len(candidates) == 1:
                    # Single match - could be hardened
                    candidate = candidates[0]
                    # If headword specified, verify it matches
                    if ref_headword and candidate['headword'] != ref_headword:
                        # Headword mismatch - this is a forward reference, not hardenable
                        continue
                    hardenable_warnings.append((
                        file_path,
                        f"Cross-reference to '{ref_headword or reading}' could be hardened with "
                        f"target_id '{candidate['id']}'. Run: python3 build/harden_references.py --apply"
                    ))
                elif len(candidates) > 1 and ref_headword:
                    # Multiple candidates with headword - check for exact match
                    for candidate in candidates:
                        if candidate['headword'] == ref_headword:
                            hardenable_warnings.append((
                                file_path,
                                f"Cross-reference to '{ref_headword}' could be hardened with "
                                f"target_id '{candidate['id']}'. Run: python3 build/harden_references.py --apply"
                            ))
                            break

    return target_id_errors, hardenable_warnings


def check_cross_references(entries_data: list[tuple[Path, dict]], all_ids: set, all_readings: set = None) -> list[tuple[Path, str]]:
    """
    Check cross_references for validity.
    Handles both legacy string format and new structured format.
    Returns a list of (file_path, error_message) for issues.
    """
    # Build reading index if not provided
    if all_readings is None:
        all_readings = set()
        for _, entry in entries_data:
            reading = entry.get('reading', '')
            if reading:
                all_readings.add(reading)

    errors = []
    for file_path, entry in entries_data:
        entry_reading = entry.get('reading', '')
        entry_headword = entry.get('headword', '')
        cross_refs = entry.get('cross_references', [])
        if cross_refs:
            for ref in cross_refs:
                if isinstance(ref, str):
                    # Legacy string format (entry ID)
                    if ref not in all_ids:
                        errors.append((
                            file_path,
                            f"Invalid cross_reference: '{ref}' does not exist"
                        ))
                elif isinstance(ref, dict):
                    # New structured format
                    ref_errors = validate_structured_cross_reference(ref, entry_reading, entry_headword)
                    for err in ref_errors:
                        errors.append((file_path, err))
                else:
                    errors.append((
                        file_path,
                        f"Invalid cross_reference format: expected string or object, got {type(ref).__name__}"
                    ))
    return errors


def validate_all_entries(project_root: Path) -> ValidationResult:
    """
    Validate all entry files in the project.

    Returns:
        ValidationResult dataclass containing validation results
    """
    schema_path = project_root / 'build' / 'schema.json'
    schema = load_schema(schema_path)

    entries_dir = project_root / 'entries'

    all_ids = set()
    total = 0
    valid = 0
    invalid_files = []
    entries_data = []  # Store (file_path, entry_data) for duplicate checking

    # Create validator once and reuse for all entries (performance optimization)
    validator = Draft7Validator(schema)

    # Collect all JSON files
    entry_files = list(entries_dir.glob('**/*.json'))

    for file_path in entry_files:
        total += 1
        errors, entry = validate_entry_file(file_path, schema, all_ids, validator)
        if errors:
            invalid_files.append((file_path, errors))
        else:
            valid += 1
            # Reuse the already-loaded entry for subsequent checks
            if entry is not None:
                entries_data.append((file_path, entry))

    # Check for duplicates among valid entries
    duplicate_errors = check_for_duplicates(entries_data)
    for file_path, error_msg in duplicate_errors:
        # Find if this file is already in invalid_files
        existing = next((i for i, (fp, _) in enumerate(invalid_files) if fp == file_path), None)
        if existing is not None:
            invalid_files[existing][1].append(error_msg)
        else:
            invalid_files.append((file_path, [error_msg]))
            valid -= 1

    # Retired ids (build/data/retired_entries.json) must stay retired, and each
    # must lead to a live entry, or its redirect page would point nowhere
    for file_path, error_msg in check_retired_entries(entries_data, project_root):
        invalid_files.append((file_path, [error_msg]))

    # Check cross_references point to existing IDs
    # These are tracked separately as warnings (don't prevent build)
    cross_ref_errors = check_cross_references(entries_data, all_ids)

    # Check for semantic issues in cross-references (homonym mismatches)
    semantic_warnings = check_cross_reference_semantics(entries_data)

    # Check timestamps for issues (future timestamps, hardcoded times)
    timestamp_warnings = check_timestamps(entries_data)

    # Check sense_numbers validity in examples
    sense_number_errors = check_sense_numbers(entries_data)

    # Check target_id validity and hardenability
    target_id_errors, hardenable_warnings = check_target_id_references(
        entries_data, all_ids, project_root
    )

    # Check for katakana in readings (should be hiragana only)
    katakana_reading_errors = check_katakana_readings(entries_data)

    # Check word link markup format and validity
    word_link_errors, word_link_warnings = check_word_links(entries_data, all_ids)

    # Check part_of_speech vs tags.pos consistency
    pos_consistency_warnings, pos_empty_count = check_pos_consistency(entries_data)

    # Furigana-brace warnings (always) and ratchet warnings (--ratchet only)
    per_entry_warnings = []
    for file_path, entry in entries_data:
        per_entry_warnings.extend((file_path, msg) for msg in entry_warnings(entry))

    return ValidationResult(
        total_count=total,
        valid_count=valid,
        invalid_files=invalid_files,
        cross_ref_errors=cross_ref_errors,
        semantic_warnings=semantic_warnings,
        timestamp_warnings=timestamp_warnings,
        sense_number_errors=sense_number_errors,
        target_id_errors=target_id_errors,
        hardenable_warnings=hardenable_warnings,
        katakana_reading_errors=katakana_reading_errors,
        word_link_errors=word_link_errors,
        word_link_warnings=word_link_warnings,
        pos_consistency_warnings=pos_consistency_warnings,
        pos_empty_count=pos_empty_count,
        entry_warnings=per_entry_warnings,
    )


def validate_single_entry(entry_path: Path, project_root: Path) -> int:
    """
    Validate a single entry file.
    Returns 0 on success, 1 on failure.
    """
    schema_path = project_root / 'build' / 'schema.json'
    schema = load_schema(schema_path)

    # Create validator once
    validator = Draft7Validator(schema)

    # Get all existing IDs for cross-reference and word link checking
    all_ids = load_all_entry_ids(project_root)

    print(f"Validating: {entry_path}")
    print("-" * 50)

    errors, entry = validate_entry_file(entry_path, schema, set(), validator)  # Don't check ID uniqueness for single entry
    warnings = []

    # Check cross-references using the already-loaded entry
    if entry is not None:
        entry_reading = entry.get('reading', '')
        entry_headword = entry.get('headword', '')
        cross_refs = entry.get('cross_references', [])
        for ref in cross_refs:
            if isinstance(ref, str):
                # Legacy string format
                if ref not in all_ids:
                    errors.append(f"Invalid cross_reference: '{ref}' does not exist")
            elif isinstance(ref, dict):
                # New structured format
                ref_errors = validate_structured_cross_reference(ref, entry_reading, entry_headword)
                errors.extend(ref_errors)

                # Check target_id validity
                target_id = ref.get('target_id')
                if target_id and target_id not in all_ids:
                    errors.append(f"Stale target_id: '{target_id}' does not exist")
                elif not target_id:
                    # Check if could be hardened (informational only for single entry)
                    reading = ref.get('reading', '')
                    if reading:
                        warnings.append(f"Cross-reference to '{ref.get('headword', reading)}' has no target_id")
            else:
                errors.append(f"Invalid cross_reference format: expected string or object")

        # Check inline word links: dead targets are errors, format issues notes.
        # Without this, `validate.py --id` passed entries whose links pointed at
        # non-existent entries — the check comprehensive_polish.md relies on.
        link_errors, link_warnings = check_word_links([(entry_path, entry)], all_ids)
        errors.extend(msg for _, msg in link_errors)
        warnings.extend(msg for _, msg in link_warnings)
        warnings.extend(entry_warnings(entry))

    if errors:
        print("Errors found:")
        for error in errors:
            print(f"  - {error}")
        return 1
    else:
        print("Entry is valid!")
        if warnings:
            print("\nNotes:")
            for warning in warnings:
                print(f"  - {warning}")
        return 0


def validate_changed_only(project_root: Path) -> int:
    """
    Validate only entry files changed compared to main branch.
    Skips cross-entry checks (duplicates, cross-references) for speed.
    Returns 0 on success, 1 on failure.
    """
    # Determine changed files
    try:
        result = subprocess.run(
            ['git', 'diff', '--name-only', 'origin/main...HEAD', '--', 'entries/'],
            capture_output=True, text=True, cwd=project_root
        )
        changed_files = [f for f in result.stdout.strip().split('\n') if f.endswith('.json')]
    except Exception:
        changed_files = []

    # Fallback: if on main or no diff found, compare against previous commit
    if not changed_files:
        try:
            result = subprocess.run(
                ['git', 'diff', '--name-only', 'HEAD~1', '--', 'entries/'],
                capture_output=True, text=True, cwd=project_root
            )
            changed_files = [f for f in result.stdout.strip().split('\n') if f.endswith('.json')]
        except Exception:
            changed_files = []

    # Uncommitted and untracked entry files count as changed too, so that
    # `make gate` run before `git add` sees brand-new entries (CI does).
    for cmd in (['git', 'diff', '--name-only', 'HEAD', '--', 'entries/'],
                ['git', 'ls-files', '--others', '--exclude-standard', '--', 'entries/']):
        try:
            result = subprocess.run(cmd, capture_output=True, text=True, cwd=project_root)
            for f in result.stdout.strip().split('\n'):
                if f.endswith('.json') and f not in changed_files:
                    changed_files.append(f)
        except Exception:
            pass

    if not changed_files:
        print("No changed entry files found.")
        return 0

    schema_path = project_root / 'build' / 'schema.json'
    schema = load_schema(schema_path)
    validator = Draft7Validator(schema)

    print(f"Validating {len(changed_files)} changed entry file(s)...")
    print("-" * 50)

    all_ids = set()
    dictionary_ids = load_all_entry_ids(project_root)
    invalid_files = []
    warned_files = []
    valid = 0

    for rel_path in changed_files:
        file_path = project_root / rel_path
        if not file_path.exists():
            continue
        errors, entry = validate_entry_file(file_path, schema, all_ids, validator)
        if entry is not None:
            link_errors, _ = check_word_links([(file_path, entry)], dictionary_ids)
            errors.extend(msg for _, msg in link_errors)
            notes = entry_warnings(entry)
            if notes:
                warned_files.append((file_path, notes))
        if errors:
            invalid_files.append((file_path, errors))
        else:
            valid += 1

    if invalid_files:
        print(f"\nFound {len(invalid_files)} invalid file(s):\n")
        for file_path, errors in invalid_files:
            rel_path = file_path.relative_to(project_root)
            print(f"  {rel_path}:")
            for error in errors:
                print(f"    - {error}")
            print()

    if warned_files:
        print(f"\nWarnings in {len(warned_files)} file(s) (do not fail validation):\n")
        for file_path, notes in warned_files:
            rel_path = file_path.relative_to(project_root)
            print(f"  {rel_path}:")
            for note in notes:
                print(f"    - {note}")
            print()

    total = valid + len(invalid_files)
    print(f"Validation complete: {valid}/{total} changed entries valid")
    print("Note: Cross-reference and duplicate checks skipped in --changed-only mode.")
    print("      (Inline word link targets ARE checked against the whole dictionary.)")
    print("Run full validation (`make validate`) to check those.")

    return 1 if invalid_files else 0


def validate_range(project_root: Path, start: int, end: int) -> int:
    """
    Validate entries in a specific numeric ID range.
    Runs full per-file validation on the subset.
    Returns 0 on success, 1 on failure.
    """
    entries_dir = project_root / 'entries'
    schema_path = project_root / 'build' / 'schema.json'
    schema = load_schema(schema_path)
    validator = Draft7Validator(schema)

    # Collect entry files in the range
    entry_files = []
    for file_path in entries_dir.glob('**/*.json'):
        # Extract numeric ID from filename (e.g., 01234_taberu.json -> 1234)
        match = re.match(r'^(\d{5})_', file_path.name)
        if match:
            numeric_id = int(match.group(1))
            if start <= numeric_id <= end:
                entry_files.append(file_path)

    if not entry_files:
        print(f"No entry files found in range {start}-{end}.")
        return 0

    print(f"Validating {len(entry_files)} entries in range {start}-{end}...")
    print("-" * 50)

    all_ids = set()
    dictionary_ids = load_all_entry_ids(project_root)
    invalid_files = []
    warned_files = []
    valid = 0
    entries_data = []

    for file_path in entry_files:
        errors, entry = validate_entry_file(file_path, schema, all_ids, validator)
        if entry is not None:
            link_errors, _ = check_word_links([(file_path, entry)], dictionary_ids)
            errors.extend(msg for _, msg in link_errors)
            notes = entry_warnings(entry)
            if notes:
                warned_files.append((file_path, notes))
        if errors:
            invalid_files.append((file_path, errors))
        else:
            valid += 1
            if entry is not None:
                entries_data.append((file_path, entry))

    # Run duplicate checks within the range
    duplicate_errors = check_for_duplicates(entries_data)
    for file_path, error_msg in duplicate_errors:
        existing = next((i for i, (fp, _) in enumerate(invalid_files) if fp == file_path), None)
        if existing is not None:
            invalid_files[existing][1].append(error_msg)
        else:
            invalid_files.append((file_path, [error_msg]))
            valid -= 1

    if invalid_files:
        print(f"\nFound {len(invalid_files)} invalid file(s):\n")
        for file_path, errors in invalid_files:
            rel_path = file_path.relative_to(project_root)
            print(f"  {rel_path}:")
            for error in errors:
                print(f"    - {error}")
            print()

    if warned_files:
        print(f"\nWarnings in {len(warned_files)} file(s) (do not fail validation):\n")
        for file_path, notes in warned_files:
            rel_path = file_path.relative_to(project_root)
            print(f"  {rel_path}:")
            for note in notes:
                print(f"    - {note}")
            print()

    total = valid + len(invalid_files)
    print(f"Validation complete: {valid}/{total} entries valid in range {start}-{end}")

    return 1 if invalid_files else 0


def main():
    """Main entry point."""
    import argparse

    parser = argparse.ArgumentParser(description='Validate dictionary entries')
    parser.add_argument('--entry', '-e', type=str, help='Path to a single entry file to validate')
    parser.add_argument('--id', type=str, help='Entry ID to validate (e.g., 00001_taberu)')
    parser.add_argument('--changed-only', action='store_true',
                        help='Validate only entry files changed since the last commit on main')
    parser.add_argument('--range', nargs=2, metavar=('START', 'END'), type=int,
                        help='Validate entries in a specific numeric ID range (e.g., --range 10000 10499)')
    parser.add_argument('--write-brace-baseline', action='store_true',
                        help='Regenerate build/data/furigana_brace_baseline.json (tolerated legacy '
                             'unbalanced/nested furigana braces) from the current entries and exit')
    parser.add_argument('--write-ratchet-baseline', action='store_true',
                        help='Regenerate build/data/ratchet_baseline.json from the current '
                             'dictionary (run right after a mechanical sweep).')
    parser.add_argument('--ratchet', action='store_true',
                        help='Also fail on missing politeness/formality, missing verb transitivity '
                             'and kana-only furigana braces, and warn on non-canonical part_of_speech '
                             '(CI: python3 build/validate.py --changed-only --ratchet)')
    args = parser.parse_args()

    global RATCHET
    RATCHET = bool(args.ratchet)
    if args.write_ratchet_baseline:
        write_ratchet_baseline(Path(__file__).resolve().parent.parent / 'entries')
        return 0

    if args.write_brace_baseline:
        return write_brace_baseline(Path(__file__).resolve().parent.parent)

    # Determine project root
    script_dir = Path(__file__).parent
    project_root = script_dir.parent

    # Check for mutually exclusive flags
    if (args.changed_only or args.range) and (args.entry or args.id):
        print("Error: --changed-only and --range cannot be used with --entry or --id")
        return 1

    # Single entry validation mode
    if args.entry:
        entry_path = Path(args.entry)
        if not entry_path.is_absolute():
            entry_path = project_root / entry_path
        if not entry_path.exists():
            print(f"Error: File not found: {entry_path}")
            return 1
        return validate_single_entry(entry_path, project_root)

    if args.id:
        # Find entry by ID
        entries_dir = project_root / 'entries'
        entry_path = None
        # Accept the full ID (00001_taberu) or just its number (00001).
        pattern = f'**/{args.id}_*.json' if args.id.isdigit() else f'**/{args.id}.json'
        for file_path in sorted(entries_dir.glob(pattern)):
            entry_path = file_path
            break
        if not entry_path:
            print(f"Error: No entry found with ID: {args.id}")
            return 1
        return validate_single_entry(entry_path, project_root)

    # Changed-only validation mode
    if args.changed_only:
        return validate_changed_only(project_root)

    # Range validation mode
    if args.range:
        return validate_range(project_root, args.range[0], args.range[1])

    # Full validation mode
    print(f"Validating entries in {project_root}")
    print("-" * 50)

    # First, validate that CROSS_REF_TYPES is in sync with schema.json
    schema_path = project_root / 'build' / 'schema.json'
    schema = load_schema(schema_path)
    sync_errors = validate_cross_ref_types_sync(schema)
    if sync_errors:
        print("\nCROSS_REF_TYPES sync errors:")
        for error in sync_errors:
            print(f"  - {error}")
        print("\nPlease ensure constants.py and schema.json are in sync before proceeding.")
        return 1

    result = validate_all_entries(project_root)

    if result.total_count == 0:
        print("No entry files found.")
        return 0

    # Report results
    if result.invalid_files:
        print(f"\nFound {len(result.invalid_files)} invalid file(s):\n")
        for file_path, errors in result.invalid_files:
            rel_path = file_path.relative_to(project_root)
            print(f"  {rel_path}:")
            for error in errors:
                print(f"    - {error}")
            print()

    # Report cross-reference warnings
    if result.cross_ref_errors:
        print(f"\nCross-reference warnings ({len(result.cross_ref_errors)} issues):\n")
        for file_path, error_msg in result.cross_ref_errors:
            rel_path = file_path.relative_to(project_root)
            print(f"  {rel_path}:")
            print(f"    - {error_msg}")
        print()

    # Report semantic warnings (homonym mismatches)
    if result.semantic_warnings:
        print(f"\nCross-reference semantic warnings ({len(result.semantic_warnings)} issues):\n")
        for file_path, warning_msg in result.semantic_warnings:
            rel_path = file_path.relative_to(project_root)
            print(f"  {rel_path}:")
            print(f"    - {warning_msg}")
        print()

    # Report timestamp warnings
    if result.timestamp_warnings:
        print(f"\nTimestamp warnings ({len(result.timestamp_warnings)} issues):\n")
        for file_path, warning_msg in result.timestamp_warnings:
            rel_path = file_path.relative_to(project_root)
            print(f"  {rel_path}:")
            print(f"    - {warning_msg}")
        print()

    # Report sense_numbers errors
    if result.sense_number_errors:
        print(f"\nSense number errors ({len(result.sense_number_errors)} issues):\n")
        for file_path, error_msg in result.sense_number_errors:
            rel_path = file_path.relative_to(project_root)
            print(f"  {rel_path}:")
            print(f"    - {error_msg}")
        print()

    # Report target_id errors (stale references)
    if result.target_id_errors:
        print(f"\nStale target_id ERRORS ({len(result.target_id_errors)} issues):\n")
        for file_path, error_msg in result.target_id_errors:
            rel_path = file_path.relative_to(project_root)
            print(f"  {rel_path}:")
            print(f"    - {error_msg}")
        print()

    # Report hardenable warnings (references that could use target_id)
    if result.hardenable_warnings:
        print(f"\nHardenable cross-references ({len(result.hardenable_warnings)} refs could be hardened):\n")
        # Only show first 10 to avoid spam
        shown = result.hardenable_warnings[:10]
        for file_path, warning_msg in shown:
            rel_path = file_path.relative_to(project_root)
            print(f"  {rel_path}:")
            print(f"    - {warning_msg}")
        if len(result.hardenable_warnings) > 10:
            print(f"\n  ... and {len(result.hardenable_warnings) - 10} more.")
            print("  Run: python3 build/harden_references.py --apply")
        print()

    # Report katakana reading errors
    if result.katakana_reading_errors:
        print(f"\nKatakana reading ERRORS ({len(result.katakana_reading_errors)} issues):\n")
        for file_path, error_msg in result.katakana_reading_errors:
            rel_path = file_path.relative_to(project_root)
            print(f"  {rel_path}:")
            print(f"    - {error_msg}")
        print()

    # Report dead word link targets (errors — the renderer drops these silently)
    if result.word_link_errors:
        print(f"\nWord link errors ({len(result.word_link_errors)} dead targets):\n")
        shown = result.word_link_errors[:10]
        for file_path, error_msg in shown:
            rel_path = file_path.relative_to(project_root)
            print(f"  {rel_path}:")
            print(f"    - {error_msg}")
        if len(result.word_link_errors) > 10:
            print(f"\n  ... and {len(result.word_link_errors) - 10} more.")
        print("\n  Fix with: python3 build/check_link_targets.py --by-target")
        print()

    # Report word link warnings
    if result.word_link_warnings:
        print(f"\nWord link warnings ({len(result.word_link_warnings)} issues):\n")
        # Only show first 10 to avoid spam
        shown = result.word_link_warnings[:10]
        for file_path, warning_msg in shown:
            rel_path = file_path.relative_to(project_root)
            print(f"  {rel_path}:")
            print(f"    - {warning_msg}")
        if len(result.word_link_warnings) > 10:
            print(f"\n  ... and {len(result.word_link_warnings) - 10} more.")
        print()

    # Report POS consistency warnings
    if result.pos_consistency_warnings:
        print(f"\nPOS consistency warnings ({len(result.pos_consistency_warnings)} issues):\n")
        shown = result.pos_consistency_warnings[:10]
        for file_path, warning_msg in shown:
            rel_path = file_path.relative_to(project_root)
            print(f"  {rel_path}:")
            print(f"    - {warning_msg}")
        if len(result.pos_consistency_warnings) > 10:
            print(f"\n  ... and {len(result.pos_consistency_warnings) - 10} more.")
        print()

    # Report furigana-brace warnings and (with --ratchet) POS rendering warnings
    if result.entry_warnings:
        print(f"\nEntry warnings ({len(result.entry_warnings)} issues):\n")
        shown = result.entry_warnings[:10]
        for file_path, warning_msg in shown:
            rel_path = file_path.relative_to(project_root)
            print(f"  {rel_path}:")
            print(f"    - {warning_msg}")
        if len(result.entry_warnings) > 10:
            print(f"\n  ... and {len(result.entry_warnings) - 10} more.")
        print()

    # Report POS empty count as informational note
    if result.pos_empty_count > 0:
        print(f"  Note: {result.pos_empty_count}/{result.valid_count} valid entries have empty tags.pos")

    print(f"Validation complete: {result.valid_count}/{result.total_count} entries valid")
    warnings = []
    if result.cross_ref_errors:
        warnings.append(f"{len(result.cross_ref_errors)} cross-reference warnings")
    if result.semantic_warnings:
        warnings.append(f"{len(result.semantic_warnings)} homonym mismatch warnings")
    if result.timestamp_warnings:
        warnings.append(f"{len(result.timestamp_warnings)} timestamp warnings")
    if result.sense_number_errors:
        warnings.append(f"{len(result.sense_number_errors)} sense_numbers errors")
    if result.target_id_errors:
        warnings.append(f"{len(result.target_id_errors)} stale target_id errors")
    if result.hardenable_warnings:
        warnings.append(f"{len(result.hardenable_warnings)} hardenable refs")
    if result.katakana_reading_errors:
        warnings.append(f"{len(result.katakana_reading_errors)} katakana reading errors")
    if result.word_link_errors:
        warnings.append(f"{len(result.word_link_errors)} word link errors")
    if result.word_link_warnings:
        warnings.append(f"{len(result.word_link_warnings)} word link warnings")
    if result.pos_consistency_warnings:
        warnings.append(f"{len(result.pos_consistency_warnings)} POS consistency warnings")
    if result.entry_warnings:
        warnings.append(f"{len(result.entry_warnings)} entry warnings")
    if warnings:
        print(f"  ({', '.join(warnings)})")

    if (result.invalid_files or result.target_id_errors
            or result.katakana_reading_errors or result.word_link_errors):
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
