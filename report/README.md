# Final report

- `report_content.md` is the unchanged Solar Pro 4 STEP 10 source.
- `report.docx` is its canonical document rendering.
- `build_report.py` is the current validated Markdown-to-DOCX formatter.
- `approved_evidence_brief.md` contains the curated project evidence and interpretation boundaries.

## Provenance and validation

Solar Pro 4 (`upstage/solar-pro4`) authored the Markdown using the STEP 10 authoring Skill snapshot (SHA-256 `219F57656F72635AA3BDE8FABE239E42BF095EB96FF3D7CFA95AD422E4DFE56A`). The current canonical `../skill/evidence-report/SKILL.md` retains that report guidance with later reproduction-readiness and rubric-alignment clarifications (current SHA-256 `003920A88C14694F7AAA8EDD4B184E91709EF72CE84F400068FE815E38C05416`); it is not claimed to be byte-identical to the STEP 10 snapshot. The original STEP 10 build used formatter SHA-256 `5CB219A2C3C8ECE9C745413E93A4F84A28FE60A62A8DE62B775D25630797D4C0`; the current formatter is a later build, SHA-256 recorded in `experiment/logs/ai_validation_log.md`. The current formatter SHA-256 is `48801F4E2456B8F1D4BA31618269B6875CA1709CA95167C2486895A28D190FD3`. It was used for a canonical re-render and passed structural checks: four embedded figures, citation/reference numbering, Times New Roman, body 11 pt, and Word-rendered page count of 13. It does not author or alter scientific prose.

The report is within the 20-page limit. Preferred word/page guidance is advisory; the report is longer than preferred and retains minor editorial repetition. Full page and claim review records are in `PROJECT_STATUS.md` and the AI validation log.

## Model settings for reproduction

The STEP 10 authoring record confirms OpenCode 1.19.5 and `upstage/solar-pro4`; the reasoning-effort label and configured/effective context length were not recorded. For the professor's OMX evaluation, choose Solar Pro 4 with the maximum context and reasoning effort the active runtime actually exposes. Resolve the model ID in that runtime rather than assuming the historical OpenCode ID is accepted. Do not map `max` to `xhigh` silently. OMX is not installed in this local environment, so OMX execution is not verified. See the root README for current provider/runtime documentation links and the distinction between historical and recommended settings.

Use the repository's verified PubMed and literature-validation metadata when writing references. Never supply author, title, journal, year, PMID, or DOI from model recall. Attach numbered citations to the claims they support and cite external figure sources in the caption or nearby prose. The canonical STEP 10 report was not changed during this guidance update.

The 2026-12-18 GitHub-only Solar reproduction was a separate evaluation, not the source of the canonical report. Its output exposed citation-metadata and figure-placement errors; the current Skill now requires record-by-record metadata checking and fixes Figure 1–4 section routing. The formatter checks syntax and number matching, but not claim-to-source relevance or section placement; those require evidence review.

## Rebuild

From the project root:

```powershell
.venv\Scripts\python.exe report\build_report.py --output report\reproduced.docx
```

```bash
.venv/bin/python report/build_report.py --output report/reproduced.docx
```

Use a fresh output path because the formatter refuses to overwrite an existing DOCX. The formatter emits word-budget warnings without blocking DOCX generation. It validates report structure, Table 1, references, required Figure directives and insertion, and document styles. Page-count verification requires the configured Word-compatible renderer; Linux/WSL remains unverified.


