# SEN457 — Applied Midterm Case (SAMPLE for practice)

**Duration:** 60 minutes · **Individual** · **Total:** 100 points
**AI tools:** *[Instructor fills in for each case: e.g. "AI assistants allowed for code only; every AI-generated cell must be marked with `# AI:` and the prompt in a comment."]*
**Allowed material:** course notebooks, your notes.

## Context
An HVAC contractor wants to predict the hourly electricity use (kWh) of a faculty building from
outdoor temperature, occupancy, hour of day and weekday. You receive six weeks of meter data
(`building_energy_messy.csv`, the Week 5 dataset).

## Tasks
1. **Clean and split (15 pts).** Fix the data problems you find; list each fix in a cleaning log
   (what, why, rows affected). Use a time-based split: first 75 % for training, last 25 % for testing.
2. **Baseline (15 pts).** Build a non-AI baseline a facilities manager could make in Excel
   (e.g. average consumption per hour and weekday type). Report its test MAE.
3. **Model (20 pts).** Train at least two ML models. Report test MAE for each.
4. **Evaluate and explain (25 pts).** Which approach would you recommend and why? Report the
   improvement over the baseline in %, and where the model makes its largest errors.
5. **Risks and limits (25 pts).** In at most 150 words: when must this model **not** be trusted?
   Address data coverage, data quality in operation, privacy and human oversight.

## Submission
One notebook (`.ipynb`) or Orange workflow + a one-page PDF with your answers to 4 and 5.

## Grading notes
Points are for **justified engineering reasoning**, not for the lowest error. A correct baseline with
an honest evaluation scores higher than a "better" model evaluated with leakage.
