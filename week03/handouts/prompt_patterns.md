# Prompt patterns for engineering work (SEN457 · Week 3)

A prompt is a **specification**. The same rules that make a good engineering spec make a good prompt:
clear scope, units, constraints, acceptance criteria.

## The RICE-VT template

| Part | Ask yourself | Example |
|---|---|---|
| **R**ole | Who should answer? | "You are a senior HVAC engineer." |
| **I**nputs | What data, with units? | "Room 8 × 6 × 3 m, 30 occupants, 6 air changes per hour." |
| **C**onstraints | Method, standard, limits, what not to do | "Use SI units. Do not invent standard clauses. If data is missing, ask." |
| **E**xpected output | Format and level of detail | "A table: quantity, formula, value, unit. Then 3 assumptions." |
| **V**erification | How will you check it? | "Add one hand-calculation check and one limiting case." |
| **T**ests | Ask for testable artefacts | "Give 5 test cases as Python asserts." |

## Patterns that work

1. **Ask for assumptions first.** "Before solving, list the assumptions you will make and the data you are missing."
2. **Step by step with units.** "Show each step with the unit of every intermediate value."
3. **Two independent methods.** "Solve it with two different methods and compare the results."
4. **Self-critique.** "Now review your answer as a sceptical checking engineer. What could be wrong?"
5. **Few-shot.** Give one fully worked example in the format you want, then the new case.
6. **Generate tests, not just code.** "Write the tests before the function."
7. **Constrain the source.** "Answer only from the attached document; quote the section; say 'not in document' otherwise."
8. **Reverse prompt.** "What questions should I ask you to specify this problem completely?"

## Anti-patterns

* "Write code for X" with no units, inputs or validity range.
* Asking for a single number with no derivation.
* Asking for references without checking them (Week 4).
* Pasting confidential data or personal data (Week 1 rule, KVKK).
* Accepting the first answer. Regenerate, compare, and test.

## Requirement → solution → tests (in-class worksheet)

| Requirement (from client) | Engineering quantity | Method / formula | Hand-check case | Limiting case | AI used for |
|---|---|---|---|---|---|
| "The lab must be well ventilated." | Required airflow (m³/h) | V × ACH | 8×6×3 m, 6 ACH → 864 m³/h | ACH = 0 → 0 | drafting the table, test cases |
| *your requirement* | | | | | |
| *your requirement* | | | | | |

Record every prompt you use for the project in your **AI use log** (prompt, output, what you changed and why).
