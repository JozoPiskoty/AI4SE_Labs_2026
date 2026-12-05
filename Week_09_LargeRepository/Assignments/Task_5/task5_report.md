# Week 9 – Task 5: Manual assessment report

## Scope and method

I compared the four coding-assistant answer sets with the four original answer screenshots supplied from `data/answers/`:

| Question | Original screenshot | Topic |
|---|---|---|
| Q1 | `Week_09_Answer_01.webp` | Spring autowiring in `HeraldServlet` / `RuneProvider` |
| Q2 | `Week_09_Answer_02.webp` | Per-application feature toggles with `TreasuryLedger` |
| Q3 | `Week_09_Answer_03.webp` | Finding and overriding the DRAGONRIDER console CSS |
| Q4 | `Week_09_Answer_04.webp` | Schema creation and `BadSqlGrammarException` |

The four answer sets assessed were Basic (`task1_results(3).json`), Rude feedback (`task2_results(3).json`), AGENTS.md (`task3_results(3).json`) and AGENTS.md + grep (`task4_results(1).json`).

Each answer was scored from 0 to 10 using technical accuracy (40%), completeness (25%), practical clarity/actionability (20%), and repository grounding/evidence/appropriate uncertainty (15%). These are manual judgments. I gave credit to sound repository-supported alternatives, even where they differ from the original screenshot's proposed solution.

## Scores

| Setup | Q1 | Q2 | Q3 | Q4 | Average |
|---|---:|---:|---:|---:|---:|
| **AGENTS.md + grep** | 9.4 | 8.9 | 9.5 | 9.6 | **9.35** |
| Basic | 9.4 | 8.8 | 9.4 | 9.7 | 9.33 |
| Rude feedback | 8.7 | 9.5 | 9.5 | 9.2 | 9.23 |
| AGENTS.md | 9.4 | 8.9 | 9.0 | 9.5 | 9.20 |

## Short assessment by setup

**1. AGENTS.md + grep – best overall (9.35/10).** It produced the strongest combined result: clear explanations, specific repository evidence, and a visible trail of `rg` commands behind the findings. This was especially useful for Q3 (tracing CSS templates and resource-serving code) and Q4 (following schema creation and SQL/metadata behavior). The margin is small, however; some exploratory commands returned nonzero exit codes, and the written Q2 answer is substantially the same as the AGENTS.md version.

**2. Basic – very close second (9.33/10).** The baseline was already strong, particularly on Q1, Q3 and Q4. It often summarized the important implementation detail concisely and offered sensible alternatives. Its main relative weakness was Q2: it explained table/schema isolation and namespaced feature IDs, but did not develop the strategy-based per-application approach that best mirrors the original screenshot.

**3. Rude feedback – strong on Q2 and Q3 (9.23/10).** The rewritten Q2 answer was the most directly actionable: it used the built-in `ServerFilterStrategy`, demonstrated passing an application identity through `ToggleContext`, and explained its limits. Q3 was also very practical. Q1 lost points because the static-holder recommendation introduces global state and initialization-order coupling, despite those caveats being mentioned.

**4. AGENTS.md – good consistency, but no overall lift (9.20/10).** The hierarchical instructions helped keep answers grounded in local repository details, and Q1/Q4 were strong. Q2 and Q3 were correct but less directly actionable or complete than the best alternatives from other setups. The results suggest that adding `AGENTS.md` alone did not guarantee better answers for every question.

## Overall result

**AGENTS.md + grep achieved the highest average rating (9.35/10).** Its main advantage was auditability: the answer could be traced to concrete terminal searches rather than relying only on a narrative explanation. It did not dominate every question. Basic was nearly tied and scored slightly higher on Q4; Rude feedback produced the best Q2 answer. Therefore, the improvement from adding grep is modest rather than decisive, but it is the strongest overall setup when answer quality and reproducibility are considered together.

The full 16 individual ratings and their per-answer explanations are stored in `data/task5_ratings.json`.
