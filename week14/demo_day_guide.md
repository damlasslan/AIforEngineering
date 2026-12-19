# Week 14 · Engineering AI project demonstrations and oral defense

## Session plan (180 min, 7 teams in class; more teams use the finals slot)
| Time | Activity |
|---|---|
| 0:00–0:10 | Set-up, order of teams, rubric reminder |
| 0:10–1:30 | Team demos 1–4 (12 min demo + 8 min defense each) |
| 1:30–1:45 | Break |
| 1:45–2:45 | Team demos 5–7 |
| 2:45–3:00 | Peer evaluation forms, course feedback, closing |

Adjust the slot length to the number of teams: 20 minutes per team is the minimum for a meaningful
individual defense.

## Demo structure (12 minutes, every team)
1. **Problem and measurable target** (1 min): from CP1.
2. **Baseline** (1 min): the non-AI solution and its measured performance (CP3).
3. **Live demo** (4 min): run the solution on data it has not seen. A recorded video is allowed only as
   backup if the live run fails.
4. **Results vs baseline** (2 min): one table, one chart, the metric and why.
5. **AI as copilot** (2 min): the controlled comparison (with vs. without AI) and two cases where AI was wrong.
6. **Risks and limits** (2 min): EU AI Act screening, top three risks, human oversight, where it must not be used.

## Individual oral defense (8 minutes per team)
The instructor asks **each member** at least one question, picked from different areas, about work they
did not present. A student who cannot explain their team's AI-generated code or analysis does not receive
credit for it (syllabus rule).

### Question bank
**Understanding (LO1)**
* Explain in your own words what this line/cell does. What happens if we change this parameter?
* Why did you choose this model over a simpler one? What did the simpler one score?
* What does your metric measure, and why is it the right one for this problem?

**Data and validation (LO3, LO5)**
* How did you split the data? Could information from the test set have leaked into training?
* Show me the cleaning log. Which step changed the most rows, and why was it justified?
* Where does your model make its largest errors? What do those cases have in common?
* If the data came from a different site / machine / season, would your result still hold? Why?

**Copilot use (LO3, LO6)**
* Show a log entry where AI was wrong. How exactly did you catch it?
* What would have taken longer without AI? How did you measure it?
* Which part of the work did you deliberately *not* give to an AI tool, and why?

**Responsible AI (LO6)**
* Which EU AI Act tier does your system fall into, and what would move it into high-risk?
* Who is accountable if your system gives a wrong output in operation?
* What personal or confidential data touched your project, and how was it protected?

**Engineering judgment (LO2, LO4)**
* Would you deploy this tomorrow? What would you need first?
* What is the simplest change that would most improve your result?

## Before the demo: run the checker
```bash
python tools/check_submission.py path/to/your_project --execute
```
It checks the required files, the AI use log (≥10 entries, ≥3 AI errors documented), the metrics file,
the risk assessment, and that every notebook runs top to bottom.

## Grading
Final grade (40 %) uses the rubric in the syllabus: A (copilot evidence) 30 %, B (solution and
reproducibility) 40 %, C (validation and responsible AI) 30 %, adjusted individually by the defense and
peer evaluation.
