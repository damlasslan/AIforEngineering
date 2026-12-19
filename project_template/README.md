# [Team name] — [Project title]

**SEN457 Artificial Intelligence · Semester project template**
Team: [Name 1 (Department)], [Name 2 (Department)], [Name 3 (Department)]
Track: [Python / Low-code]

> Copy this folder to start your project. Replace every `[...]`. Keep the structure: the final checker
> (`python tools/check_submission.py <your folder> --execute`) expects these files.

## 1. Problem and measurable target (CP1)
[One paragraph: the engineering problem, who has it, and the measurable target, e.g. "detect pump
failures 7 days ahead with recall ≥ 0.7 at ≤ 1 false alarm per week".]

## 2. How to run (≤ 5 steps)
1. `pip install -r requirements.txt` (or open `notebooks/` in Google Colab)
2. Put the data in `data/` (see `docs/checkpoints.md`, CP2, for source and licence)
3. Run `notebooks/baseline_vs_ai.ipynb` top to bottom
4. Results appear in `results/metrics.json`

## 3. Folder structure
| Path | What goes here | Rubric part |
|---|---|---|
| `ai_use_log.csv` | every meaningful AI interaction: prompt, output, verification, errors | A (30 %) |
| `notebooks/` | reproducible code (or Orange `.ows` workflows for the low-code track) | B (40 %) |
| `data/` | data or a script that downloads it; **no personal or confidential data** | B |
| `results/metrics.json` | baseline vs AI on the same test set | C (30 %) |
| `docs/checkpoints.md` | CP1–CP5 submissions | in-term |
| `docs/risk_assessment.md` | EU AI Act screening, risk register, human oversight | C |
| `docs/model_card.md` | one-page model card | C |
| `docs/peer_review_form.md` | used in Week 13 | in-term |

## 4. Results summary
| Approach | [metric] on test set | Notes |
|---|---|---|
| Baseline (no AI): [describe] | [ ] | |
| AI solution: [describe] | [ ] | |

## 5. AI use statement
[Which AI tools were used, for what, and how outputs were verified. Required in every submission.]
