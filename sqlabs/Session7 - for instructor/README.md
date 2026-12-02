# Session 7 — Monitoring & Maintenance

Instructor materials for the SMS spam project: English exercises and slides, Hebrew teaching notes. Start with [INSTRUCTOR_NOTES_HE.md](INSTRUCTOR_NOTES_HE.md) for the opening correction, expected numerical results and teaching prompts.

The four labs now require small technical tasks alongside interpretation. Students keep their work locally: **no names, uploads or submissions**.

| Part | Slides | Teaching minutes | Hands-on |
| --- | --- | ---: | ---: |
| 1. What should we monitor? | 2–11 | 18 | 10 |
| 2. Drift in SMS messages | 12–23 | 35 | 15 |
| 3. A simple monitoring report | 24–33 | 35 | 25 |
| 4. What happens after an alert? | 34–43 | 30 | 0 |
| 5. Guided lab and recap | 44–52 | 55 | 45 |

**173 minutes of planned teaching + 7 flexible support minutes = 180 minutes.** Hands-on work remains 95 minutes. Setup belongs before class; breaks are additional.

| Lab | Technical practice | Hebrew guide |
| --- | --- | --- |
| [Lab 1](labs/lab1/README.md) | Calculate HTTP error and predicted spam rates from a log with no message bodies; reveal separate labels to evaluate the synthetic sample. | [Guide and correction](labs/lab1/INSTRUCTOR_GUIDE_HE.md) |
| [Lab 2](labs/lab2/README.md) | Complete three feature summaries; probe case-insensitive URL detection; compare percentage points. | [Solutions](labs/lab2/INSTRUCTOR_GUIDE_HE.md) |
| [Lab 3](labs/lab3/README.md) | Complete a share/delta calculation, generate a report, then alter one feature in a separate experiment. | [Solutions and experiment](labs/lab3/instructor/ANSWER_KEY_HE.md) |
| [Lab 4](labs/lab4/README.md) | Compare full length distributions, calculate the URL-share change, and test inclusive alert thresholds of 60 and 70 pp. | [Solutions and decision guidance](labs/lab4/instructor/ANSWER_KEY_HE.md) |

All data, predictions, labels and service facts are synthetic. No classifier training, deployment or final test-set use is involved. Labs 2–4 contain no predictions or true labels. Their input changes do not establish a change in model quality. A new reliably labelled sample with matching predictions can evaluate the active model separately; that result describes the evaluated sample.

## Files and preparation

- [Working PowerPoint](output/Session7.pptx): 52 slides, including the preserved cover, five part openings with three objectives each, and six short discussion questions. [PDF](output/Session7.pdf) is the current slides-only preview. New slides include Hebrew speaker notes with suggested answers.
- [Part objectives](SESSION7_OVERVIEW.md), [teaching plan](planning/SESSION7_PLAN.md) and [file guide](FILES_GUIDE.md).
- The working deck’s additions are authored in [slides/session7_teaching_additions.json](slides/session7_teaching_additions.json). Update them with scripts/add_teaching_slides.py; this preserves the deck’s existing slides and replaces the marked additions on repeated runs.
- The earlier per-part sources remain in slides/partN/slides.json; CONTENT.md contains their English text and Hebrew notes. The original builder produces the separate Session7_Monitoring_Maintenance deck.
- Distribute [Session7 - for students](<../Session7 - for students/>) after running scripts/package_students.py. Instructor notes and solutions are excluded from that package.
- Lab 1 uses standard-library Python 3.10+. Labs 2–4 need their supplied requirements; use a separate environment from the existing model. Labs 3–4 retain Evidently 0.7.23, pandas 2.2.3 and NumPy 2.2.6.
- Prepared reports and summaries support a fallback. The Lab 3 experiment is generated separately when run.

## Update the working presentation

```bash
python scripts/add_teaching_slides.py --input output/Session7.pptx
```

Use short objective introductions and discussion prompts within the planned teaching/buffer time. Lab time remains unchanged. Current deck checks are in [output/qa/session7-teaching/checks.json](output/qa/session7-teaching/checks.json).

## Earlier source build and lab verification

From this folder, with the relevant build/lab environments installed:

```bash
python scripts/build_presentation.py --all
python scripts/check_lab2.py --write-materials
python scripts/check_monitoring_labs.py --lab-python /path/to/lab/python
python scripts/check_technical_exercises.py
python scripts/package_students.py
```

The technical check runs completed student copies without changing the distributed TODO files. Presentation rendering additionally needs LibreOffice Impress and python3-uno; see scripts/render_presentation.py and [FINAL_QA_REPORT.md](FINAL_QA_REPORT.md) for current verification and limits. The builder uses [Session 6](reference/session6.pptx) as its local style reference. Save manual PowerPoint changes before rebuilding. [API references](reference/EVIDENTLY_API.md) document the reporting and metric definitions.
