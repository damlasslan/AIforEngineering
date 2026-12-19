# SEN457 Artificial Intelligence — Applied AI for Multidisciplinary Engineering

Course materials for a 14-week, 3-hour-per-week faculty elective open to all engineering departments.
Each week has a slide deck (shared separately) and the lab material in this repository.

**Principle:** Understand → Apply → Validate. Every lab compares an AI approach with a non-AI baseline
and ends with a validation check.

## Weekly materials
| Week | Topic | Lab material | Project checkpoint |
|---|---|---|---|
| 1 | AI in engineering; AI use policy, KVKK | [Rules vs learning](week01/notebooks/01_rules_vs_learning.ipynb) · [Anonymise before upload](week01/notebooks/02_anonymize_before_upload.ipynb) · [handouts](week01/handouts) | AI use log starts |
| 2 | How AI works; LLMs, hallucination | [How a model learns](week02/notebooks/01_how_a_model_learns.ipynb) · [Tiny language model](week02/notebooks/02_tiny_language_model.ipynb) · [Compare AI answers](week02/notebooks/03_compare_ai_answers.ipynb) | Track chosen |
| 3 | Prompt design, AI-assisted problem solving | [Verify AI-generated code](week03/notebooks/01_verify_ai_generated_code.ipynb) · [prompt patterns](week03/handouts/prompt_patterns.md) | CP1 |
| 4 | AI for research and documentation; references, IP | [Reference checker](week04/notebooks/01_reference_checker.ipynb) | — |
| 5 | Engineering data: cleaning, leakage, bias | [Clean engineering data](week05/notebooks/01_clean_engineering_data.ipynb) | CP2 |
| 6 | Supervised learning | [Regression and classification](week06/notebooks/01_supervised_learning.ipynb) | — |
| 7 | Evaluation I: metrics, baselines | [Evaluation and baselines](week07/notebooks/01_evaluation_and_baselines.ipynb) | CP3 |
| 8 | Unsupervised learning, anomaly detection; midterm case | [Clustering and anomalies](week08/notebooks/01_clustering_and_anomaly_detection.ipynb) · [sample case](week08/midterm_case/sample_case_sheet.md) · [sample solution](week08/notebooks/02_midterm_case_sample_solution.ipynb) | Midterm |
| 9 | Evaluation II: testing LLM outputs | [Evaluating LLM outputs](week09/notebooks/01_evaluating_llm_outputs.ipynb) | — |
| 10 | AI-assisted design: surrogates, uncertainty | [Surrogate model design](week10/notebooks/01_surrogate_model_design.ipynb) | CP4 |
| 11 | Multimodal AI: signals and images | [Signal and image classifiers](week11/notebooks/01_signal_and_image_classifiers.ipynb) · [Teachable Machine guide](week11/handouts/teachable_machine_guide.md) | — |
| 12 | RAG assistants and agents | [RAG assistant and agent](week12/notebooks/01_rag_assistant_and_agent.ipynb) | — |
| 13 | Responsible engineering AI: EU AI Act, NIST AI RMF | [Risk assessment and fairness](week13/notebooks/01_risk_assessment_and_fairness.ipynb) | CP5 |
| 14 | Project demonstrations and oral defense | [Demo day guide](week14/demo_day_guide.md) · [submission checker](tools/check_submission.py) | Final |

**Semester project:** start from [`project_template/`](project_template) (AI use log, checkpoints CP1–CP5,
risk assessment, model card, baseline-vs-AI notebook).

## Running the notebooks
* **Google Colab (recommended):** open a notebook on GitHub and replace `github.com` with
  `colab.research.google.com/github` in the URL. Every notebook generates its own data, so nothing else
  needs to be uploaded. (While this repository is private, Colab asks for GitHub authorisation.)
* **Locally:** `pip install -r project_template/requirements.txt`, then `jupyter lab`.
* **Low-code track:** CSV copies of all datasets are in [`datasets/csv/`](datasets/csv) for Excel,
  Orange Data Mining or Teachable Machine.

## Data
All datasets are **synthetic**, generated from fixed seeds by [`datasets/generators.py`](datasets/generators.py),
so they contain no personal or confidential data and every student gets the same numbers. They are built
on realistic engineering relations (Abrams' law, vibration spectra, fin heat transfer...) but are teaching
data, not measurements. Regenerate the CSVs with `python datasets/make_datasets.py`.

## Checking a submission
```bash
python tools/check_submission.py path/to/team_project --execute
```

## Slide decks (Claude artifacts, private to the instructor until shared)

| Week | Topic | Deck |
|---|---|---|
| 1 | AI in engineering | https://claude.ai/artifact/3fpKD1UMhMpuiyvMmKjjb1 |
| 2 | How AI works | https://claude.ai/artifact/UQZqyV87NJmyKt6sMcTkWx |
| 3 | Prompt design and AI-assisted problem solving | https://claude.ai/artifact/K5ueCfuk3rjoGiEq5HkN9F |
| 4 | AI for research and technical documentation | https://claude.ai/artifact/2kYwk3DbXKyBg4ZthQkELe |
| 5 | Engineering data | https://claude.ai/artifact/LZ53kA4Haf9wiacCxZ5Jgq |
| 6 | Supervised learning | https://claude.ai/artifact/GHdg7b36hY77VxLnVvBvEY |
| 7 | Evaluation I: metrics and baselines | https://claude.ai/artifact/HpyGLUt7XQMvSaR3Bkf93L |
| 8 | Unsupervised learning, anomaly detection and midterm | https://claude.ai/artifact/Lswrhuy3r3xZnwSvyjmUDT |
| 9 | Evaluation II: testing LLM outputs | https://claude.ai/artifact/3gtRzxm2V4gnaiE8goFipK |
| 10 | AI-assisted design and simulation | https://claude.ai/artifact/QG2Anj4NdLSrDgJjhH3rWQ |
| 11 | Multimodal AI: signals and images | https://claude.ai/artifact/54LjU5aMDQf1fPMCe6mift |
| 12 | RAG assistants and agents | https://claude.ai/artifact/N9LKQ88Bv4wpKhSfa6v7DN |
| 13 | Responsible engineering AI | https://claude.ai/artifact/HBkdqnrEGv5YX4ca7gSng3 |
| 14 | Project demonstrations and oral defense | https://claude.ai/artifact/HpWHqhRFnyGFZkUJ4eSiR3 |
