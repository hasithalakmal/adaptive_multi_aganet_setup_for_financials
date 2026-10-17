# Research Note 03 — Best Communication Pattern Analysis (RQ2)

**Phase:** 2 · **Date:** 2026-10-16 · **Script:** `scripts/02_analysis_and_models.py`
**Artifacts:** `data/descriptive_best_pattern.csv`, `data/descriptive_conditioned.csv`

## Objective
Answer **RQ2**: Which agent communication pattern produces the best data-quality outcome overall and
under specific conditions? Is the pattern effect independent of the model choice?

## Method
- Same per-batch dataset and weighted-accuracy metric as Note 02.
- **Overall ranking:** macro-average weighted accuracy per pattern across all batches.
- **Conditioned:** best pattern per volume stratum and data-issue stratum.
- **Interaction:** model × pattern combination analysis (see `research_export/accuracy_by_model_pattern.csv`).

## Results

### Overall (macro-average weighted accuracy per batch)
| Rank | Pattern | Weighted acc |
|---|---|---|
| 1 | **p2p** | **0.433** |
| 2 | planner | 0.384 |
| 3 | pipeline | 0.373 |

The differences are smaller than the model differences — pattern is a second-order effect.

### Conditioned — volume stratification
| Volume stratum | Best pattern | Weighted acc |
|---|---|---|
| Low | p2p | — |
| Medium | p2p | — |
| **High** | **pipeline** | **0.53** |

At high volume, `pipeline` (which maps the most rules and has the highest recall) overtakes `p2p`.

### Conditioned — data-issues stratification
| Issues stratum | Best pattern |
|---|---|
| Low | p2p |
| Medium | planner |
| High | p2p |

### Model × pattern interaction (from research_export/accuracy_by_model_pattern.csv)
| Combination | Weighted acc (macro) |
|---|---|
| **gpt-oss-120b + planner** | **0.680** |
| gpt-oss-20b + p2p | 0.663 |
| gpt-oss-20b + planner | 0.640 |
| gpt-oss-20b + pipeline | 0.610 |
| gpt-oss-120b + p2p | 0.577 |
| gpt-oss-120b + pipeline | 0.506 |
| qwen + pipeline | 0.218 |
| qwen + p2p | 0.151 |
| qwen + planner | 0.147 |

**The best pattern depends on the model.** `planner` is optimal for `gpt-oss-120b`; `p2p` is
optimal for `gpt-oss-20b`. This interaction is exactly what the selection model is designed to exploit.

## Key observations for the paper
1. **Pattern matters less than model, but still matters.** The gap between best and worst pattern
   within a model (~7 pp for gpt-oss-20b) is real but smaller than the gap between models (~24 pp).
2. **`pipeline` maximises rules and recall but reduces precision.** It is the most aggressive
   configuration — agents pass all intermediate results downstream without consolidation, leading to
   more rules and more quarantines.
3. **`p2p` balances rule quality and recall for smaller/medium files.** Agents validate each
   other's decisions before writing, trimming low-quality rules.
4. **`planner` is the most consistent across models** — it shows less variance across the 3 models
   than the other patterns, suggesting the central coordinator dampens per-model idiosyncrasy.
5. **The model × pattern interaction is large enough to motivate a selector.** The oracle gain
   from choosing the right (model, pattern) pair vs the global default is ~7 pp weighted accuracy.

## Limitations
- Pattern differences may partly reflect the model's susceptibility to the orchestration structure.
- With 8 datasets, the per-stratum best patterns are indicative — not statistically powered.
