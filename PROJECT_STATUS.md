# Project status ? submission staging

## Scope

Primary outcome: AO 341 (learning and memory impairment). AO 352 is supplemental. Psychiatric associations and pharmacogenomic/individual-response differences are supporting analyses. AOP 12/13/48 are used only where study context fits. Human evidence guides human applicability; Mouse/Rat studies remain supporting mechanistic evidence.

**User-approved primary question:** Can integrating multiple biological databases explain the biological mechanisms of reported learning and memory impairment and adverse effects related to drug interactions involving INCB-controlled substances?

Approved case roles remain: PCP/defined ?9-THC sequential mouse study; cocaine?ethanol human PK comparator; methadone/CYP2B6 PGx support. No formal synergy/additivity is claimed without appropriate direct evidence.

## Audited source-scale results

- INCB master: 373 list records; manual-review queue: 81 records (not exclusions).
- ChEMBL: 4,488 activity records, 254 targets; target-organism counts: Human 755, Mouse 229, Rat 2,931, Other/Unknown 573.
- Integrated evidence: 38,863 rows; database linkage: 18,543 rows; full network: 80 nodes/123 edges.
- AOP-specific KER audit: 29 rows (not assumed to be 29 unique KERs).

Counts describe retrieved/processed records and are not independent experiments, effect sizes, toxicity, or risk.

## Submission staging status

This is a local report-generation/reproduction candidate, not ready for public release. The Required inputs in `experiment/tables/report_input_manifest.csv` are now present locally, including the instructor review PDF at the repository-relative `Downloads/` path, and final Figures 1?4 PNGs are present with source-matching SHA-256 hashes. Additional saved inputs required by the README-documented offline analysis/figure scripts were copied where available and recorded in the Manifest; their statically enumerated input paths now resolve locally.

Public redistribution and external-AI transmission are distinct from local inclusion. Rights-pending local files are identified in the Manifest and explicitly ignored by Git; no files are tracked or committed. Ignore rules are not a permission grant or complete access control. No external AI service received these files in this step. The exact future provider/model execution mode remains unverified; upstream copyright/source terms must be resolved before transfer or public release.

STEP 07-FORMATTER is complete for local technical preparation. `report/build_report.py` is present; a repository-local `.venv` with Python 3.14.7 and pinned formatter dependencies passed synthetic DOCX tests, including Figure insertion, seven negative cases, external-working-directory path resolution, overwrite protection, fail-closed behavior without a renderer, and the 20-page rejection check using Microsoft Word pagination. No research report was generated.

Solar report generation remains blocked: required course, CTD/PubMed-derived, and page-specific AOP-Wiki inputs have unresolved external-transfer authority. OpenCode configuration names `upstage/solar-pro4` and its API endpoint, but no live model request or account/service-mode check was performed. Do not transmit the required files until permissions are confirmed.

`report/report_content.md` and the final DOCX do not exist. The isolated formatter environment is ignored by Git; no shared Python packages were changed. The current Git-filtered payload still omits 22 required inputs, so GitHub-only reproduction is unavailable. The analysis stack was not clean-installed or run; Linux/WSL formatter execution is untested. No Solar call, commit, or upload occurred.


## STEP 07-FINAL-EXECUTION — report generated (2026-12-15)

The previous status paragraphs describing report generation as blocked or absent are historical and superseded by this entry. In a separate authoring copy of the candidate repository, Solar Pro 4 (`upstage/solar-pro4`) generated the first report using the required one-sentence prompt. The copy contained project-authored evidence summaries and final figures, but not raw CTD/PubMed payloads or research scripts. The resulting Markdown and DOCX were copied unchanged to `report/`; their hashes and validation details are in `experiment/logs/ai_validation_log.md`.

Microsoft Word verified 10 pages; the DOCX has four embedded final figures, Times New Roman and 11 pt body text. No PDF, GitHub upload, or post-generation content edit occurred. The report is CONDITIONAL PASS: Results prose omits the required representative psychiatric association details, and some project-derived references point to CTD/export paths excluded from a public checkout. Solar could not extract the instructor review PDF text. Linux/WSL and public GitHub-only reproduction remain unverified; external-source redistribution and provider telemetry are not independently established. The original research repository remains preserved.

## Erratum — psychiatric result coverage

Correction to the STEP 07-FINAL-EXECUTION review above: the report does include a representative psychiatric association in Report Section 5.1, naming PCP–schizophrenia (CTD) and CNR1–schizophrenia with identifiers and Open Targets score. The earlier note that this was missing was incorrect and is withdrawn. Remaining report limitation: some cited project source paths point to raw exports excluded from the authoring copy/public candidate, and the approved brief path is not consistently written relative to repository root. Report content remains unchanged.

## STEP 08 current status (2026-12-15)

The report Skill and fixed DOCX formatter were refined without changing the approved research results, Figure 1–4 originals, or the STEP 07 report. A formatter probe confirmed that Table 1's title and all 11 rows remain on one page when they fit, and each Figure shares a page with its caption. The preferred report length is now 8–10 pages; 20 pages remains the hard maximum and body type remains 11 pt.

The new isolated Solar attempt used the approved curated 35-file input set and explicit `upstage/solar-pro4`, with the required one-sentence prompt. It stopped when the tool permission review rejected Solar's Python environment check. No new report output was created. The prior STEP 07 report remains preserved and unchanged; a pre-run copy is also stored outside the repository at `<EXTERNAL_STEP07_BACKUP_DIR>/`. Revised Figure 3 placement, report page count, and all-page visual review are NOT VERIFIED. Do not call this report-generation success. No GitHub upload occurred.

Table 1 pagination comparison: preserved STEP 07 DOCX had its title and first five rows on page 1 and rows 6–11 on page 2. A temporary formatter build of that same source placed the title and all 11 rows together on page 2. The revised probe rendered to 11 pages; this is not the page count of a new report. Figure PNG hashes matched the new isolated copy. The CLI wrapper returned exit 0, but its trace records the rejected Python-check tool and there are no new report outputs; report generation did not succeed.

## STEP 08-RETRY diagnosis (2026-12-15)

OpenCode trace shows Solar's Bash call was rejected before execution because noninteractive `opencode run --dir <EXTERNAL_STEP08_RUN_DIR> --pure` requested external-directory permission for `D:\*`, outside the configured `<USER_PROFILE>` workspace. The denied command used `cd /d ... && python ...`; the Bash call never ran, so no interpreter path was resolved. Host PowerShell's bare `python` resolves to Miniforge, while the project interpreter is `<PROJECT_ROOT>\.venv\Scripts\python.exe`. OpenCode help labels `--auto` dangerous; it was not used. No permission config changed and no retry/report generation occurred. A safe retry needs scoped approval for the isolated run directory only and explicit project-venv invocation; the broad `D:\*` request is not approved.

## STEP 08-RECOVERY correction (2026-12-15)

The isolated Solar Pro 4 report was completed after citation corrections. The final authoring Markdown and DOCX were preserved under `<EXTERNAL_STEP08_RUN_DIR>/report/`; the DOCX was structurally validated and rendered to 13 pages with four unchanged Figures. The main project report remains the STEP 07 version pending STEP 09 refinement and consolidation. Numbered citations match references, but review identified a project-count citation placement that needs correction and a sparse final references page. STEP 09 is addressing these editorial issues; no GitHub upload has occurred.

## STEP 09 current state (2026-12-15)

Latest Solar-authored report pair: `report/report_content_step09.md` and `report/report_step09_final.docx`. The DOCX was generated by the unchanged fixed Formatter using the project `.venv`, validated at 12 pages, Times New Roman, 11 pt body, and four embedded original Figures. Table 1 is whole on page 2; Figure/caption pairs are co-located; Figure 3 precedes its detailed explanation. Citation/reference numbering matches. The report is within the 20-page maximum but misses the preferred 8–10 pages; Section 2.5 table still splits over pages 4–5 and repeats species counts shown in Figure 2. The canonical STEP 07 report paths are unchanged because the DOCX was held open by another process. A matched versioned pair is provided until that document is closed. `.archive/` contains ignored backups, Solar workspaces, and execution traces. External work folders remain untouched; no GitHub upload.

Canonical promotion remains blocked: 
eport/report.docx is held open by another process. The verified Step 09 report pair remains available at the versioned paths; the prior canonical pair is unchanged.

## STEP 10 report candidate — 2026-12-16

Current candidate files: `report/report_content_step10.md` (Solar-authored Markdown) and `report/report_step10_final.docx`. The DOCX was generated by the unchanged fixed formatter and rendered by Microsoft Word to 13 pages. Four Figure images are embedded byte-identically to the approved source PNGs; body font is Times New Roman 11 pt; citation/reference numbering matches. Table 1 is intact on page 2 and Figure/caption pairs are co-located.

The AOP 12 KER audit confirms KER 353 as Event 381 -> Event 55, Low; all eight AOP 12 edges match the processed AOP source snapshot and saved validation records. The candidate is under the 20-page maximum but exceeds the 8-10 page preference and retains repeated 80/123 graph counts, some repeated Section 3 explanation, unnumbered bold 5.1/5.2 labels, and a sparse final reference page. Overall result: CONDITIONAL PASS. The older canonical report pair remains unchanged pending review; there was no GitHub upload.

## STEP 10-LAYOUT (2026-12-16)

Generated `report/report_step10_layout.docx` from the unchanged `report/report_content_step10.md` using the project formatter and `.venv`. Microsoft Word rendered 15 pages; the full page sequence was visually reviewed. Table 1 (including intro and title) is on page 2. Figure/caption pages: F1 p.3, F2 p.5, F3 p.6, F4 p.10. Sections 3 and 5 and References start on new pages. The psychiatric and PGx headings render as 5.1 and 5.2. Body text remains 11 pt, A4 with 20 mm margins, and all four embedded PNGs hash-match the approved source images. The Markdown SHA-256 remains `78209CC7449F5353C7DD0AE64FA3C9374B47887F17CB3A17F70C9F1592AA551F`; DOCX SHA-256 is `E533622917BEAC7F1FFB2617939B4233A7A6AA2EF124630DE066664C2144882C`. Page count increased from 13 to 15 because headings and complete paragraphs/groups are kept together. The final long project-source reference remains alone on page 15. No report prose, research data, analysis, or figure was changed; no Solar run or GitHub upload occurred.


## STEP 11-FINAL ? Skill adopted; report generation blocked (2026-12-16)

The approved `SKILL_redesign_v2.md` was adopted as canonical `skill/evidence-report/SKILL.md`; the previous canonical files were preserved under `.archive/step11_final/20261216_230925/`. The README now distinguishes Solar Markdown authorship from local DOCX formatting.

Solar Pro 4 (`upstage/solar-pro4`) was invoked with the required prompt. One invocation resolved the wrong OpenCode project root and accessed several project reports/logs outside the approved curated input list; the trace and exact files are documented in `experiment/logs/ai_validation_log.md`. No writes succeeded. A corrected isolated run and its single allowed correction both returned no Markdown; in the correction run, OpenCode did not expose the path-limited `write` tool. No report Markdown or DOCX was generated, and no fallback model was used. Existing canonical and STEP 10 report files, research data, analyses, and Figures remain unchanged. Further Solar execution is paused pending a verified scoped write configuration and user authorization.


## FINALIZATION — submission candidate selected (2026-12-16)

STEP 11 Solar Pro 4 Markdown was preserved unchanged at `.archive/step11_final/20261216_230925/report_content_step11_failed.md` (SHA-256 `783499c632ad4021b54a3f30c5edc6378f6017ce8662039f6b81aee0e8412be4`). The single additional authorized run still hit OpenCode's scoped report-write denial. Formatter rejected conversion because the prose has no numbered in-text citations; no STEP 11 DOCX exists, and no further Solar run was made.

The recommended current submission candidate is the previously reviewed STEP 10 pair: `report/report_content_step10.md` and `report/report_step10_final.docx` (13 pages; citation set [1]–[13]; four source-identical Figures; 11 pt; visually reviewed). Status remains CONDITIONAL PASS for the preferred-length and editorial residuals. The 15-page layout-specific rendering is not preferred because of forced page starts and a lone final reference page. Canonical `report_content.md` / `report.docx` remain the older STEP 07 pair.

No deletion, commit, or upload occurred. Repository inventory counted 444 files / 109,282,740 bytes excluding `.venv` and Python caches; `.archive/` holds 323 files / 71,201,231 bytes and is ignored. Manifest has 87 rows with separate local inclusion and public redistribution fields. GitHub release remains not ready pending a file-level rights review and explicit release allowlist. External STEP 07/08 workspaces mentioned in historical logs were not rechecked or deleted. Details and hashes are in `experiment/logs/ai_validation_log.md`.


The STEP 10 candidate was authored with the earlier STEP 10 Skill snapshot and formatter build preserved under `.archive/step10/baseline/` and `.archive/step10/solar_workspace/`; it was not generated under the currently adopted Skill v2. Its Solar event trace, source Markdown, and DOCX are retained for provenance. Do not attribute the current canonical Skill v2 to that report.

## FINAL PROJECT CLEANUP — 2026-12-17

- Report gate remains CONDITIONAL, so the recommended STEP 10 candidate was not promoted over the existing canonical report pair. This preserves the candidate and avoids claiming it was generated with the current canonical Skill v2. The README now records the current folder structure, research scope, databases, offline analysis command, formatter command, report status, and rights/reproduction limits.
- The current Formatter regenerated the STEP 10 candidate to an archive-only verification DOCX; it passed format validation, Word reported 13 pages, and citation/reference checks passed. The temporary regenerated DOCX was then removed. The selected candidate Markdown/DOCX remain unchanged.
- Moved the failed STEP 11 Markdown, alternate 15-page STEP 10 layout DOCX, and the v2 source copy to `.archive/`. Removed active STEP 09 Markdown/DOCX and the redesign draft only after their SHA-256 matched exact archived copies. Removed `report/__pycache__/build_report.cpython-314.pyc`; no research data, analysis output, final Figure, validation record, or current report candidate was deleted.
- Manifest review: 87 entries; all required file paths exist. Twelve absent paths are optional historical/superseded or withheld Figure files. No required manifest reference became invalid through cleanup; the manifest was not altered because its existing status fields already mark these absent files as optional/withheld.
- No analysis or Figure inputs were moved. The report folder still contains both the older canonical STEP 07 pair and the recommended versioned STEP 10 pair because promotion is gated on full report/Skill alignment. The Skill folder now contains only canonical `SKILL.md`.
- GitHub protection review: `.archive/`, `.venv/`, credentials/config patterns, cache/temp patterns and specified source-data paths are ignored. The four final PNGs are also currently ignored/public-hold in the manifest. Git has zero tracked files. Ignore rules do not establish redistribution permission; no commit, push, or upload was performed.
- Active README/status/log files had user-profile and external-workspace absolute paths replaced with portable placeholders. Raw OpenCode traces remain unchanged under ignored `.archive/` for provenance. External STEP 07/08 workspaces were not inspected or deleted outside the project boundary; their deletion eligibility is NOT VERIFIED.
- Final inventory: see the completion record below for current file and byte counts. Overall submission readiness remains CONDITIONAL; public GitHub release is NOT READY until file-level redistribution review and explicit allowlist preparation are complete.

## FINALIZATION CLEANUP RESULT — 2026-12-17

- Current inventory excludes `.venv/` and Python caches: 437 files, 108,295,022 bytes. `.archive/` contains 323 files, 72,174,323 bytes. The selected STEP 10 source and DOCX remain in `report/`; current canonical STEP 07 Markdown/DOCX remain unchanged. Because STEP 10 is conditional and not generated under current Skill v2, the standard canonical pair was not replaced.
- Archived: failed STEP 11 Markdown at `.archive/step11_final/20261216_230925/report_content_step11_failed.md`; STEP 10 layout-only DOCX at `.archive/step10_layout/report_step10_layout.docx`; Skill v2 source copy at `.archive/step11_final/20261216_230925/SKILL_redesign_v2_used.md`.
- Removed active STEP 09 Markdown and DOCX only after SHA-256 equality with copies already in `.archive/step10/baseline/`. Removed active redesign draft only after equality with its existing archived copy. Deleted the clear formatter cache `report/__pycache__/build_report.cpython-314.pyc`, empty cache directory, five temporary audit helper scripts created during this turn, and the archive-only rebuilt STEP 10 verification DOCX after recording its passing check. No research data, analysis result, evidence record, Figure, or selected candidate was deleted.
- The current Formatter successfully regenerated the STEP 10 DOCX from its unchanged Markdown in an archive-only check; formatter validation passed and Microsoft Word reported 13 pages. Candidate DOCX and Markdown hashes did not change. All four Figure files remain at their approved paths; prior byte-identity validation in the STEP 10 audit is retained.
- Manifest has 87 rows and zero missing required paths. Twelve missing paths are optional historical, superseded, or withheld Figure files; their existing classifications are retained, so no Manifest change was needed. Git index remains empty. `.gitignore` excludes `.archive/`, `.venv/`, credentials and designated restricted files; final Figures are currently ignored and held from public release.
- Root and report-folder READMEs now describe the actual tree, validated findings, environment/formatter commands, candidate status, and publication limits. Active documentation/logs replace local user-profile and external-workspace absolute paths with placeholders; raw session evidence remains only in `.archive/`.
- No external workspace was deleted or checked outside `D:/final_datamining/`. The external STEP 07 backup and STEP 08 run workspace mentioned in preserved history remain deletion-eligibility NOT VERIFIED. No GitHub commit or upload occurred.
- Final disposition: local project organization CONDITIONAL PASS; report finalization CONDITIONAL PASS; GitHub publication NOT READY until Skill/report provenance is resolved and a rights-cleared public allowlist is approved.

## FINAL SUBMISSION — 2026-12-17

The verified STEP 10 Solar Pro 4 (`upstage/solar-pro4`) report is now the canonical pair at `report/report_content.md` and `report/report.docx`. Source Markdown and DOCX hashes are `78209CC7449F5353C7DD0AE64FA3C9374B47887F17CB3A17F70C9F1592AA551F` and `B1216CEE887A951423F40DACA83ED2C5A7E2A4FAD0B8CC3ACA23BF3198611757`. It is 13 pages in Word 16.0, with Times New Roman 11 pt body and four byte-identical approved PNG figures. Current canonical Skill is restored to the exact STEP 10 authoring snapshot (SHA-256 `219F57656F72635AA3BDE8FABE239E42BF095EB96FF3D7CFA95AD422E4DFE56A`); do not claim the report was generated with Skill v2. The current formatter (`48801F4E2456B8F1D4BA31618269B6875CA1709CA95167C2486895A28D190FD3`) successfully re-rendered the unchanged Markdown and passed structural verification; initial STEP 10 formatter differed and is recorded in AI validation history.

The report meets required document conditions and stays within the 20-page maximum. Preferred length and minor editorial issues remain advisory. All required Manifest entries exist (87 total; 12 absent entries are optional historical/PDF figures). The four final PNGs are included in the GitHub candidate allowlist with source-specific reuse notes. Git index remains empty; no commit or upload occurred. Full GitHub-only analytical reproduction and Linux/WSL execution are not verified; public release still requires final review of individual external-source terms and the actual Git-filtered payload. See `README.md`, `report/README.md`, Manifest, and `experiment/logs/ai_validation_log.md`.

Public candidate-set detail: 66 non-ignored untracked files, 11,842,537 bytes (~11.29 MiB); Git index has zero tracked files. No API/token-like patterns or personal profile paths were found in this candidate scan. Four final Figure PNGs are included; their PDF counterparts remain withheld. Although all 48 Required Manifest files exist locally, 13 are absent from the GitHub-filtered set because of source/publication holds: chemical master and mapping/manual-review validation files; two CTD tables; AOP applicability and audit files; literature validation and claim-validation records; two historical/figure-source tables; STEP05 fix summary; and Table 1 extraction summary. Exact paths are enumerated in `experiment/logs/ai_validation_log.md`. GitHub-only analysis/report reproduction is not complete.


## GitHub reproducibility input supplement ? 2026-12-17

This update supersedes earlier status text stating that 13 Required inputs were withheld, that only 35 of 48 Required entries were in the public set, or that GitHub publication was not ready. The allowlisted candidate now contains 94 files (35,183,092 bytes before this status-only edit), including all 56 Manifest entries marked Required or with a Required qualifier. The 28 supplemental files and their source-specific conditions are recorded in the Manifest and README.

The candidate was copied into `.archive/github_repro_test_20261217` and tested using a new isolated environment built from `requirements.txt`. The saved-data analysis completed with zero API calls; the four regenerated Figure PNGs were pixel-identical to the canonical images; and the Formatter rendered the unchanged canonical Markdown into a separate 13-page DOCX with four images and 11 pt body text. This validates the documented Windows offline workflow. Linux/WSL and a new Solar Pro 4 generation were not tested.

No canonical report, Markdown, Skill, Formatter, Figure, research input, or saved analysis result was changed. The current change set is staged for the authorized GitHub update; remote verification follows the push. Historical cleanup and upload status entries above are retained as audit history.
