# Quality Metrics

**Generated**: 2026-12-01 by `pipeline/metrics_report.py` from `pipeline/metrics-history.jsonl` (1896 runs since 2026-06-10) and `reviews/decisions.jsonl` (23075 adjudication lines). Do not edit by hand; rerun the script. The narrative history that used to live on this page is preserved in git (`git log -- planning/wiki/topics/quality-metrics.md`).

## How to read this page

- **Frontier** is the next entry ID of the sequential polish lane. **Review queue** is `reviews/queue.txt`: entries changed since their last external review (each session's `make index` appends the entries it changed, the accuracy sweep drains). **Precision** is the share of reviewer flags that were applied; reject and flag (to curator) are the rest.
- Per-family precision requires the `family` field that `build/review_accuracy.py` (prompt version 4, 2026-09-02) stamps on every issue; older decisions show as `(unlabelled)`.

## Weekly summary (last 16 weeks)

| Week | Runs | Modes | Entries changed | Flags applied / rejected | Frontier | Review queue | Candidates | Entries | OpenRouter $ |
|---|---|---|---|---|---|---|---|---|---|
| 2026-W34 | 11 | pol4 acc2 sys1 new2 wik2 | 270 | 18 / 117 | 7005 | 10801 | 151 | 30524 | 0.20 |
| 2026-W35 | 14 | pol5 acc4 sys2 new2 wik1 | 529 | 96 / 384 | 7059 | 10810 | 152 | 30564 | 1.10 |
| 2026-W36 | 16 | pol5 acc4 sys3 new2 can1 wik1 | 4129 | 254 / 293 | 7116 | 12190 | 199 | 30604 | 2.29 |
| 2026-W37 | 20 | pol6 acc6 sys6 new2 | 511 | 499 / 192 | 7340 | 10321 | 211 | 30683 | 3.52 |
| 2026-W38 | 42 | pol15 acc13 sys10 new4 | 1795 | 977 / 839 | 8076 | 4106 | 178 | 30784 | 6.73 |
| 2026-W39 | 65 | pol19 acc19 sys16 new6 wik1 | 2690 | 581 / 749 | 8652 | 3014 | 113 | 30883 | 25.13 |
| 2026-W40 | 218 | pol65 acc37 sys56 new32 can2 wik1 | 8721 | 349 / 1097 | 9847 | 6063 | 58 | 31370 | 104.98 |
| 2026-W41 | 206 | pol62 acc27 sys56 new25 can7 wik1 | 7210 | 213 / 562 | 10899 | 7607 | 68 | 31706 | 105.02 |
| 2026-W42 | 112 | pol28 acc19 sys24 new10 can5 wik1 | 2035 | 281 / 975 | 11371 | 2855 | 92 | 31881 | 95.48 |
| 2026-W43 | 93 | pol21 acc20 sys17 new11 can4 | 2130 | 877 / 427 | 11724 | 2566 | 147 | 32046 | 87.51 |
| 2026-W44 | 87 | pol21 acc17 sys15 new23 can3 | 3858 | 2824 / 50 | 12070 | 5211 | 580 | 32373 | 78.42 |
| 2026-W45 | 132 | pol32 acc24 sys24 new38 can5 | 4655 | 2419 / 60 | 12536 | 7999 | 384 | 32925 | 81.26 |
| 2026-W46 | 124 | pol35 acc23 sys25 new25 can8 | 3259 | 1579 / 21 | 13174 | 8968 | 332 | 33340 | 77.68 |
| 2026-W47 | 133 | pol33 acc25 sys24 new21 can5 | 2734 | 949 / 33 | 13691 | 8684 | 167 | 33687 | 85.47 |
| 2026-W48 | 83 | pol22 acc10 sys16 new14 can5 | 1211 | 298 / 9 | 14082 | 7348 | 74 | 33897 | 44.03 |
| 2026-W49 | 9 | pol2 acc2 sys1 new1 can1 | 98 | 14 / 0 | 14117 | 7100 | 92 | 33917 | 4.61 |

Latest detector queue depths (2026-11-28): furigana_format 180, artifacts 21, tag_drift 1214

## Reviewer-flag precision, last 30 days

| src/dim | apply | reject | flag | precision |
|---|---|---|---|---|
| accuracy/gloss | 393 | 2 | 4 | 98% |
| accuracy/gloss-meaning | 2 | 0 | 1 | 67% |
| accuracy/notes | 3175 | 77 | 7 | 97% |
| accuracy/tags | 333 | 17 | 0 | 95% |
| accuracy/translation | 929 | 7 | 0 | 99% |
| accuracy/translation-meaning | 3 | 0 | 0 | 100% |
| accuracy/wrong-category | 1 | 0 | 0 | 100% |
| conjugation/conjugation | 1 | 1 | 0 | 50% |
| self-check/gloss | 22 | 0 | 0 | 100% |
| self-check/notes | 207 | 14 | 0 | 94% |
| self-check/tags | 42 | 3 | 0 | 93% |
| self-check/translation | 48 | 0 | 0 | 100% |

| dim:family | apply | reject | flag | precision |
|---|---|---|---|---|
| conjugation:model | 1 | 1 | 0 | 50% |
| gloss-meaning:gloss-meaning | 2 | 0 | 1 | 67% |
| gloss:gloss-meaning | 414 | 2 | 4 | 99% |
| gloss:translation-meaning | 1 | 0 | 0 | 100% |
| notes:notes-fact | 3371 | 91 | 7 | 97% |
| notes:register | 11 | 0 | 0 | 100% |
| tags:register | 159 | 17 | 0 | 90% |
| tags:wrong-category | 216 | 3 | 0 | 99% |
| translation-meaning:translation-meaning | 3 | 0 | 0 | 100% |
| translation:translation-meaning | 977 | 7 | 0 | 99% |
| wrong-category:wrong-category | 1 | 0 | 0 | 100% |

## Reviewer-flag precision, all time

| src/dim | apply | reject | flag | precision |
|---|---|---|---|---|
| None/gloss | 3 | 9 | 0 | 25% |
| None/notes | 3 | 9 | 0 | 25% |
| None/tags | 2 | 8 | 0 | 20% |
| None/translation | 0 | 7 | 0 | 0% |
| accuracy-review/furigana | 1 | 10 | 0 | 9% |
| accuracy-review/gloss | 1 | 19 | 2 | 5% |
| accuracy-review/tags | 32 | 260 | 0 | 11% |
| accuracy-review/translation | 4 | 24 | 0 | 14% |
| accuracy/gloss | 1263 | 1027 | 36 | 54% |
| accuracy/gloss-meaning | 2 | 0 | 1 | 67% |
| accuracy/gloss/translation | 0 | 0 | 1 | 0% |
| accuracy/notes | 5991 | 2169 | 43 | 73% |
| accuracy/tags | 9541 | 4971 | 1115 | 61% |
| accuracy/translation | 1656 | 631 | 11 | 72% |
| accuracy/translation-meaning | 3 | 0 | 0 | 100% |
| accuracy/wrong-category | 1 | 0 | 0 | 100% |
| conjugation/conjugation | 4 | 1 | 1 | 67% |
| furigana-screening/furigana | 0 | 1 | 0 | 0% |
| furigana/furigana | 52 | 2281 | 4 | 2% |
| furigana/tags | 1 | 0 | 0 | 100% |
| screening/furigana | 0 | 515 | 0 | 0% |
| self-check/furigana | 3 | 65 | 0 | 4% |
| self-check/gloss | 149 | 213 | 12 | 40% |
| self-check/notes | 451 | 431 | 3 | 51% |
| self-check/tags | 532 | 577 | 96 | 44% |
| self-check/translation | 152 | 179 | 6 | 45% |

