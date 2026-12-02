# Working presentation update — 2 December 2026

[Session7.pptx](output/Session7.pptx) now contains 52 slides: 41 retained slides (including the original cover), five part objectives slides and six short discussion slides. Each part opening has three objectives. Suggested answers and teaching prompts are embedded in Hebrew notes. The lab prompts follow the practice-only format and point to the integrated lab guides.

Package entries/relationships, retained slide order, original cover, shape geometry and media, part openings, question anchors, numbering, word budgets, font sizes, new-slide bounds/overlap and RTL notes passed checks. All visible text on the new and revised slides appeared in the rendered PDF. Contact sheets of all additions and revised practice slides were visually reviewed. A repeated update on a temporary copy preserved slide content, order, geometry and notes without duplicating slides or package parts.

Current evidence: [teaching additions checks](output/qa/session7-teaching/checks.json). [Session7.pdf](output/Session7.pdf) is the current preview. Rendering used LibreOffice 7.3.7.2 with DejaVu Sans/Liberation Sans font substitutions. The PPTX retains Aptos/Arial declarations. PowerPoint desktop and a separate notes PDF were not checked; notes were verified directly inside the PPTX.

The earlier per-part source build and lab verification below describe the 1 December revision.

---

# Session 7 — Verification of the 1 December 2026 revision

**Passed:** the completed technical exercises, both report scripts and notebooks, the revised slide sources and embedded Hebrew notes, and the slides-only PDF. Student exercises retain their intentional TODOs. No classifier was trained or run.

## Executed lab checks

- `scripts/check_lab2.py --write-materials`: incomplete starter and completed student copy, all three summaries, independent CSV calculations, URL cases, inclusive 100-character boundary and computed fallback.
- `scripts/check_technical_exercises.py`: completed temporary copies of Labs 1, 3 and 4; body-free rates and separate label matching; unchanged predictions with different quality under different truth; undefined zero-denominator quality; isolated feature experiment; preservation of baseline report and source CSVs; full length distributions; same-mean/different-distribution example; inclusive 60 pp alert and 70 pp non-alert; JSON output; execution from another working directory.
- `scripts/check_monitoring_labs.py --lab-python …`: both report scripts and both notebooks executed with Python 3.10 and the pinned core lab packages; independent features, input error cases, dataset argument roles and expected report flags. Local Jupyter connections were needed for execution. The notebooks keep clean output cells.

Results: Lab 1 HTTP errors 0%, predicted spam 50%, mean latency 55 ms; with separate synthetic truth TP=2, FP=1, FN=1, TN=2 and precision/recall 66.7%. Lab 2/3 length 25.4→109.0 and URL 20%→80%; long-message share in Lab 2 0%→80%. Lab 3 feature experiment sets current URL share to 0% while preserving length. Lab 4 length distribution unchanged, mean 75.7; URL 10%→70%, delta 60 pp; alert true at 60 and false at 70.

Current machine-readable evidence:

- [Lab 2](output/qa/labs/lab2-checks.json)
- [Technical exercises](output/qa/labs/technical-exercises.json)
- [Scripts and notebooks](output/qa/labs/checks.json)
- [Deck and PDF](output/qa/revision-2026-12-01.json)
- [Student package](output/qa/student-package-checks.json)

## Presentation checks

The 45-slide editable PPTX was rebuilt from the revised JSON sources. All source text and Hebrew notes matched the embedded presentation; note paragraphs retain RTL settings. Package relationships, slide bounds, text-box overlap, word budgets and body font sizes passed. All expected slide text appeared in the newly rendered 45-page PDF. The Part 1 and revised lab instruction slides were inspected in a contact sheet without visible clipping or collisions.

Part 1 is 18 minutes. Planned teaching totals 173 minutes plus 7 flexible support minutes in the 180-minute slot. Hands-on time remains 95 minutes.

LibreOffice 7.3.7.2 was temporarily extracted under /tmp for PDF export. The renderer substituted DejaVu Sans for Aptos and Liberation Sans for Arial; the PPTX still requests the original fonts. PowerPoint desktop rendering was not checked. A separate export of actual notes pages could not connect through UNO; Hebrew notes were instead verified directly inside the PPTX. No new notes PDF verification is claimed.

## Package and practical limits

The student package is generated from an explicit file list and excludes instructor guides, solutions and the note-bearing deck. It includes the new exercise scripts and notebooks. Name fields and required submissions were removed; DECISION_NOTES.md replaces the old submission template. Student files are synchronized after the final source changes.

Linux execution was checked; Windows/macOS commands were reviewed, not executed. Classroom timing is a plan, not a student trial. All observations and quality values refer to authored synthetic scenarios, not production performance. Prepared chart/browser evidence and the older organization/render records in output/qa describe the earlier revision; the records linked above identify the current verification scope.
