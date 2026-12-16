# Final report

- `report_content.md` is the unchanged Solar Pro 4 STEP 10 source.
- `report.docx` is its canonical document rendering.
- `build_report.py` is the current validated Markdown-to-DOCX formatter.
- `approved_evidence_brief.md` contains the curated project evidence and interpretation boundaries.

## Provenance and validation

Solar Pro 4 (`upstage/solar-pro4`) authored the Markdown using the STEP 10 authoring Skill, which is preserved as the canonical `../skill/evidence-report/SKILL.md` (SHA-256 `219F57656F72635AA3BDE8FABE239E42BF095EB96FF3D7CFA95AD422E4DFE56A`). The original STEP 10 build used formatter SHA-256 `5CB219A2C3C8ECE9C745413E93A4F84A28FE60A62A8DE62B775D25630797D4C0`; the current formatter is a later build, SHA-256 recorded in `experiment/logs/ai_validation_log.md`. The current formatter SHA-256 is `48801F4E2456B8F1D4BA31618269B6875CA1709CA95167C2486895A28D190FD3`. It was used for a canonical re-render and passed structural checks: four embedded figures, citation/reference numbering, Times New Roman, body 11 pt, and Word-rendered page count of 13. It does not author or alter scientific prose.

The report is within the 20-page limit. Preferred word/page guidance is advisory; the report is longer than preferred and retains minor editorial repetition. Full page and claim review records are in `PROJECT_STATUS.md` and the AI validation log.

## Rebuild

From the project root:

```powershell
.venv\Scripts\python.exe report\build_report.py --output report\reproduced.docx
```

```bash
.venv/bin/python report/build_report.py --output report/reproduced.docx
```

Use a fresh output path because the formatter refuses to overwrite an existing DOCX. The formatter emits word-budget warnings without blocking DOCX generation. It validates report structure, Table 1, references, required Figure directives and insertion, and document styles. Page-count verification requires the configured Word-compatible renderer; Linux/WSL remains unverified.


