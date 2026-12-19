# Final report

- [`report.docx`](report.docx) is the approved Solar Pro 4 report (10 Microsoft Word pages, 11 pt body, A4, 20 mm margins, four figures and three tables). Its SHA-256 is recorded in `../experiment/logs/ai_validation_log.md`.
- [`report_content.md`](report_content.md) is the Solar-authored Markdown source. For repository portability, only its four Figure image paths were normalized from the local review archive to `experiment/figures/final/`; no report prose was changed.
- [`build_report.py`](build_report.py) converts Markdown to DOCX and checks document structure; it does not author or change scientific prose.
- [`reference_registry.csv`](reference_registry.csv) is the verified bibliography metadata and claim-source map supplied for report authorship.
- [`approved_evidence_brief.md`](approved_evidence_brief.md) summarizes approved project findings and their interpretation boundaries.

## Provenance

The report was authored and editorially refined by Upstage Solar Pro 4 through OpenCode using model ID `upstage/solar-pro4`. The last recorded run requested reasoning variant `max`; effective context was not verified. This was an editorial revision using an existing draft, not an independent Skill-only reproduction. The report was not regenerated during final publication. The report-authoring Skill snapshot and the current delivery Skill are distinguished in the AI validation log; the current Skill includes repository-path updates made after the approved DOCX was produced.

## Rebuild

From the repository root, install dependencies from `requirements.txt`, then run:

```powershell
.venv\Scripts\python.exe report\build_report.py --output report\reproduced.docx
```

```bash
.venv/bin/python report/build_report.py --output report/reproduced.docx
```

Use a new output path. The formatter validates required sections, tables, figure references, citation numbering, and document styles. Word pagination can vary by renderer; full-page raster review was not completed for the approved DOCX. Solar Pro 4 independent reproduction and OMX compatibility have not been tested as part of this publication step.
