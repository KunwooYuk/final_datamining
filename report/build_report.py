#!/usr/bin/env python3
"""Convert Solar-authored report Markdown into a validated DOCX.

This formatter handles document structure only. It does not author or revise
scientific content. All paths in Markdown are resolved from the repository root.
"""
from __future__ import annotations

import argparse
import os
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path
from typing import Iterable

from docx import Document
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Inches, Pt
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_INPUT = ROOT / "report" / "report_content.md"
DEFAULT_OUTPUT = ROOT / "report" / "report.docx"
FIGURES = {
    1: "experiment/figures/final/figure1_database_integration.png",
    2: "experiment/figures/final/figure2_species_data_coverage.png",
    3: "experiment/figures/final/figure3_aop12_biological_mechanism.png",
    4: "experiment/figures/final/figure4_integrated_evidence_appraisal.png",
}
FIGURE_RE = re.compile(r"^!\[Figure\s+([1-4])\]\(([^)]+)\)\s*$")
CAPTION_RE = re.compile(r"^\*\*Figure\s+([1-4])\.\*\*\s+(.+?)\s*$")
CITATION_RE = re.compile(r"(?<![\w])\[(\d+)\](?!\s*\()")
REF_RE = re.compile(r"^\[(\d+)\]\s+\S")
INLINE_RE = re.compile(r"(\*\*.+?\*\*|__.+?__|`[^`]+`|(?<!\*)\*[^*\n]+\*(?!\*)|(?<![\w])_([^_\n]+)_(?![\w]))")
LINK_RE = re.compile(r"\[([^\]]+)\]\((https?://[^)]+)\)")
LINK_WORD_RE = re.compile(r"\[([^\]]+)\]\((https?://[^)]+)\)")
URL_RE = re.compile(r"https?://[^\s)\]>]+", re.I)
DOI_RE = re.compile(r"\b10\.\d{4,9}/[-._;()/:A-Z0-9]+", re.I)
MACHINE_ID_RE = re.compile(r"(?<!\w)[A-Z0-9]+(?:[._:/=-][A-Z0-9]+)+(?!\w)", re.I)
PATH_RE = re.compile(r"(?<![\w])(?:[A-Z]:[\\/])?(?:[\w.-]+[\\/])+[\w.-]+(?:\.[\w.-]+)?", re.I)
TOKEN_RE = re.compile(r"[\w]+(?:[-'’][\w]+)*", re.UNICODE)

WORD_BUDGETS = (
    ("Introduction & Data Sources", 400, 500),
    ("Data Integration", 300, 350),
    ("Data Analysis", 300, 350),
    ("Biological Mechanism", 750, 850),
    ("Integrated Results", 500, 550),
    ("Evidence Appraisal", 250, 300),
    ("Discussion & Conclusion", 700, 850),
    ("References", 300, 400),
)
MAIN_SECTION_RE = re.compile(r"^#{1,6}\s+(\d+)\.\s+(.+?)\s*#*\s*$")
SUBSECTION_RE = re.compile(r"^#{1,6}\s+(2\.3|4\.3)\b.*$", re.I)
CAPTION_LINE_RE = re.compile(r"^\*\*(?:Figure|Table)\s+\d+\.\*\*\s+(.+?)\s*$", re.I)
TABLE_TITLE_LINE_RE = re.compile(r"^\*\*Table\s+\d+\.\s+.+\*\*\s*$|^Table\s+\d+\.\s+.+$", re.I)
MODEL_LINE_RE = re.compile(r"^AI writing model:\s*.*$", re.I)
IMAGE_DIRECTIVE_RE = re.compile(r"^!\[Figure\s+\d+\]\([^)]+\)\s*$", re.I)
WORD_CITATION_RE = re.compile(r"(?<!\w)\[(?:\d+)(?:\s*[,;\u2013-]\s*\d+)*\](?!\s*\()")

REQUIRED_SECTIONS = (
    "1. Introduction & Data Sources",
    "2. Data Integration & Analysis",
    "3. Biological Mechanism",
    "4. Integrated Results",
    "5. Discussion & Conclusion",
    "6. References",
)
TABLE1_TITLE = "Table 1. Database sources, extracted information, and analytical contributions."


class ValidationError(Exception):
    """Raised for required report-format or input validation failures."""


def _md_plain(text: str) -> str:
    text = re.sub(r"`([^`]*)`", r"\1", text)
    text = re.sub(r"\*\*(.*?)\*\*|__(.*?)__", lambda m: m.group(1) or m.group(2), text)
    text = re.sub(r"\*(.*?)\*|_(.*?)_", lambda m: m.group(1) or m.group(2), text)
    return text.strip()


def _normalise_heading(text: str) -> str:
    return re.sub(r"\s+", " ", _md_plain(text)).strip().casefold()


def _pipe_cells(line: str) -> list[str]:
    s = line.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|"):
        s = s[:-1]
    return [cell.strip().replace(r"\|", "|") for cell in s.split("|")]


def _is_table_separator(line: str) -> bool:
    cells = _pipe_cells(line)
    return bool(cells) and all(re.fullmatch(r":?-{3,}:?", c.replace(" ", "")) for c in cells)


def _figure_directives(lines: list[str]) -> list[tuple[int, str]]:
    found = []
    for line_no, line in enumerate(lines, 1):
        stripped = line.strip()
        if stripped.startswith("![Figure"):
            match = FIGURE_RE.fullmatch(stripped)
            if not match:
                raise ValidationError(f"Line {line_no}: malformed Figure directive; expected exact ![Figure N](repository-relative-path) syntax.")
            found.append((int(match.group(1)), match.group(2)))
    return found


def validate_markdown(text: str, repo_root: Path = ROOT) -> list[str]:
    """Validate report contract. Returns warnings; raises on required failures."""
    lines = text.splitlines()
    errors: list[str] = []
    headings = [_normalise_heading(m.group(1)) for line in lines if (m := re.match(r"^#{1,6}\s+(.+?)\s*#*\s*$", line))]
    for section in REQUIRED_SECTIONS:
        if _normalise_heading(section) not in headings:
            errors.append(f"Missing required report section: {section}")

    nonempty = [(i, line.strip()) for i, line in enumerate(lines) if line.strip()]
    title_pos = next((j for j, (_, line) in enumerate(nonempty) if line.startswith("# ")), None)
    if title_pos is None:
        errors.append("Missing report title (level-one Markdown heading).")
    else:
        model_line = nonempty[title_pos + 1][1] if title_pos + 1 < len(nonempty) else ""
        if not re.fullmatch(r"AI writing model:\s*[^\[\]()]+\s*\([^()]+\)\s*", model_line):
            errors.append("Actual AI model name and model ID must appear immediately below the title as 'AI writing model: Name (ID)'.")

    plain = "\n".join(_md_plain(x) for x in lines)
    if TABLE1_TITLE.casefold() not in plain.casefold():
        errors.append("Required Table 1 title is missing.")
    table_title_line = next((i for i, line in enumerate(lines) if TABLE1_TITLE.casefold() in _md_plain(line).casefold()), None)
    if table_title_line is None or not any("|" in lines[i] for i in range(table_title_line + 1, min(table_title_line + 4, len(lines)))):
        errors.append("Table 1 title is present without a following Markdown table.")
    elif table_title_line is not None:
        header_line = next((i for i in range(table_title_line + 1, min(table_title_line + 4, len(lines))) if lines[i].strip().startswith("|")), None)
        if header_line is not None:
            expected_columns = ["database", "extracted information", "identifier", "records", "analytical contribution"]
            observed_columns = [_md_plain(cell).casefold() for cell in _pipe_cells(lines[header_line])]
            if observed_columns != expected_columns:
                errors.append(f"Table 1 columns must be {expected_columns}; found {observed_columns}.")
            if header_line + 1 >= len(lines) or not _is_table_separator(lines[header_line + 1].strip()):
                errors.append("Table 1 header must be followed immediately by a Markdown separator row.")
            elif header_line + 2 >= len(lines) or not lines[header_line + 2].strip().startswith("|"):
                errors.append("Table 1 must contain at least one data row after its separator.")

    try:
        directives = _figure_directives(lines)
    except ValidationError as exc:
        errors.append(str(exc))
        directives = []
    nums = [n for n, _ in directives]
    if sorted(nums) != [1, 2, 3, 4]:
        errors.append(f"Figure directives must include Figures 1–4 exactly once; found {nums}.")
    for number, path in directives:
        expected = FIGURES[number]
        if path.replace("\\", "/") != expected:
            errors.append(f"Figure {number} has invalid path '{path}'; expected '{expected}'.")
        image_path = repo_root / expected
        if not image_path.is_file():
            errors.append(f"Figure {number} image file is missing: {expected}.")
        else:
            try:
                with Image.open(image_path) as image:
                    image.verify()
            except Exception as exc:
                errors.append(f"Figure {number} image cannot be decoded ({type(exc).__name__}): {expected}.")
        pos = next((i for i, line in enumerate(lines) if FIGURE_RE.fullmatch(line.strip()) and int(FIGURE_RE.fullmatch(line.strip()).group(1)) == number), None)
        caption = None
        if pos is not None:
            for candidate in lines[pos + 1:]:
                if candidate.strip():
                    caption = candidate.strip()
                    break
        cap_match = CAPTION_RE.fullmatch(caption or "")
        if not cap_match or int(cap_match.group(1)) != number:
            errors.append(f"Figure {number} must be followed by its own '**Figure {number}.** ...' caption.")

    refs_heading = next((i for i, line in enumerate(lines) if re.match(r"^#{1,6}\s+6\.\s*References\s*$", line.strip(), re.I)), None)
    if refs_heading is None:
        refs_heading = next((i for i, line in enumerate(lines) if re.match(r"^#{1,6}\s+References\s*$", line.strip(), re.I)), len(lines))
    citations = {int(n) for line in lines[:refs_heading] for n in CITATION_RE.findall(line) if not line.strip().startswith("![Figure")}
    if not citations:
        errors.append("No numbered in-text citation (e.g. [1]) was found before References.")
    references: list[int] = []
    for line in lines[refs_heading + 1:]:
        match = REF_RE.match(line.strip())
        if match:
            references.append(int(match.group(1)))
    if not references:
        errors.append("Numbered reference entries were not found under References.")
    if len(references) != len(set(references)):
        errors.append("Duplicate numbered reference entries were found.")
    if citations and set(references) != citations:
        errors.append(f"Citation/reference numbers do not match (citations={sorted(citations)}, references={sorted(set(references))}).")
    if references and sorted(references) != list(range(1, max(references) + 1)):
        errors.append("Reference numbering must be sequential starting at [1].")

    if errors:
        raise ValidationError("\n".join(f"- {error}" for error in errors))
    return []


def _budget_tokens(text: str) -> list[str]:
    """Tokenize rendered visible text with stable handling for identifiers/URLs/paths."""
    text = LINK_WORD_RE.sub(lambda m: f"{m.group(1)} BUDGETTOKENURL", text)
    text = WORD_CITATION_RE.sub(" ", text)
    protected: list[str] = []

    def protect(match: re.Match[str]) -> str:
        protected.append(match.group(0))
        return f"BUDGETTOKEN{len(protected) - 1}"

    # Protect machine-like visible values before Markdown punctuation is removed.
    for pattern in (URL_RE, DOI_RE, PATH_RE, MACHINE_ID_RE):
        text = pattern.sub(protect, text)
    text = re.sub(r"^\s*#{1,6}\s*", "", text, flags=re.M)
    text = re.sub(r"^\s*(?:[-*+]\s+|\d+[.)]\s+)", "", text, flags=re.M)
    text = re.sub(r"\*\*|__|\*|`", "", text)
    text = text.replace("|", " ")
    tokens = TOKEN_RE.findall(text)
    return tokens


def audit_word_budget(text: str) -> dict:
    """Audit the eight non-overlapping report blocks without modifying source text."""
    lines = text.splitlines()
    sections: dict[int, list[str]] = {i: [] for i in range(1, 7)}
    current: int | None = None
    title_lines: list[str] = []
    subsection_counts = {"2.3": 0, "4.3": 0}
    main_heading_counts = {i: 0 for i in range(1, 7)}
    unit_lines: dict[str, list[str]] = {name: [] for name, _, _ in WORD_BUDGETS}
    unit_lines["Introduction & Data Sources"].extend(
        line for line in lines if line.startswith("# ")
    )

    section2_mode = "Data Integration"
    section4_mode = "Integrated Results"
    for line in lines:
        stripped = line.strip()
        if MODEL_LINE_RE.fullmatch(stripped) or IMAGE_DIRECTIVE_RE.fullmatch(stripped):
            continue
        main = MAIN_SECTION_RE.match(stripped)
        if main:
            current = int(main.group(1))
            if current not in sections:
                current = None
                continue
            main_heading_counts[current] += 1
            if current == 2:
                section2_mode = "Data Integration"
            if current == 4:
                section4_mode = "Integrated Results"
            sections[current].append(line)
            continue
        if current is None:
            continue
        sub = SUBSECTION_RE.match(stripped)
        if sub:
            marker = sub.group(1)
            subsection_counts[marker] += 1
            if marker == "2.3":
                section2_mode = "Data Analysis"
            elif marker == "4.3":
                section4_mode = "Evidence Appraisal"
        sections[current].append(line)

    unit_lines["Introduction & Data Sources"].extend(sections[1])
    if not sections[1]:
        # Let the structural validator provide its usual missing-section details;
        # budget audit still reports this block as empty and therefore actionable.
        pass
    section2_mode = "Data Integration"
    for line in sections[2]:
        sub = SUBSECTION_RE.match(line.strip())
        if sub and sub.group(1) == "2.3":
            section2_mode = "Data Analysis"
        unit_lines[section2_mode].append(line)
    unit_lines["Biological Mechanism"].extend(sections[3])
    section4_mode = "Integrated Results"
    for line in sections[4]:
        sub = SUBSECTION_RE.match(line.strip())
        if sub and sub.group(1) == "4.3":
            section4_mode = "Evidence Appraisal"
        unit_lines[section4_mode].append(line)
    unit_lines["Discussion & Conclusion"].extend(sections[5])
    unit_lines["References"].extend(sections[6])

    errors: list[str] = []
    warnings: list[str] = []
    counts: dict[str, int] = {}
    for number, count in main_heading_counts.items():
        if count != 1:
            errors.append(f"Report Section {number} must appear exactly once for word-budget allocation; found {count}.")
    for marker, count in subsection_counts.items():
        if count != 1:
            errors.append(f"Required budget boundary subsection {marker} must appear exactly once; found {count}.")

    for name, target, maximum in WORD_BUDGETS:
        count = len(_budget_tokens("\n".join(unit_lines[name])))
        counts[name] = count
        if count > maximum:
            warnings.append(f"{name}: {count} words exceeds recommended upper guidance {maximum} by {count - maximum}.")
        elif count > target:
            warnings.append(f"{name}: {count} words exceeds target {target} by {count - target}.")

    caption_counts: list[tuple[int, int]] = []
    for line_no, line in enumerate(lines, 1):
        match = CAPTION_LINE_RE.fullmatch(line.strip())
        if match:
            count = len(_budget_tokens(line.strip()))
            caption_counts.append((line_no, count))
            if count > 60:
                warnings.append(f"Line {line_no}: caption is {count} words; exceeds recommended upper guidance 60.")
            elif not 30 <= count <= 50:
                warnings.append(f"Line {line_no}: caption is {count} words; target range is 30-50.")

    paragraph_warnings: list[tuple[int, int, int]] = []
    current = None
    in_table = False
    for line_no, line in enumerate(lines, 1):
        stripped = line.strip()
        if MAIN_SECTION_RE.match(stripped):
            current = int(MAIN_SECTION_RE.match(stripped).group(1))
            in_table = False
            continue
        if not stripped:
            in_table = False
            continue
        if current == 6 or IMAGE_DIRECTIVE_RE.fullmatch(stripped) or CAPTION_LINE_RE.fullmatch(stripped) or TABLE_TITLE_LINE_RE.fullmatch(stripped):
            continue
        if MODEL_LINE_RE.fullmatch(stripped):
            continue
        if stripped.startswith("|"):
            in_table = True
            continue
        if in_table or stripped.startswith("<!--") or re.match(r"^#{1,6}\s", stripped):
            continue
        if re.match(r"^(?:[-*+]\s+|\d+[.)]\s+)", stripped):
            continue
        count = len(_budget_tokens(stripped))
        sentence_count = len(re.findall(r"[.!?](?:['\"”’)]*)?(?=\s|$)", stripped))
        if not 60 <= count <= 100 or not 2 <= sentence_count <= 4:
            paragraph_warnings.append((line_no, count, sentence_count))
    for line_no, count, sentences in paragraph_warnings:
        warnings.append(f"Line {line_no}: paragraph advisory ({count} words, {sentences} sentence-boundary marks; expected 60-100 words and 2-4 sentences).")

    body_total = sum(counts[name] for name, _, _ in WORD_BUDGETS[:-1])
    reference_total = counts["References"]
    total = body_total + reference_total
    if total > 4150:
        warnings.append(f"Grand total: {total} words exceeds recommended upper guidance 4,150 by {total - 4150}.")
    elif total > 3500:
        warnings.append(f"Grand total: {total} words exceeds target 3,500 by {total - 3500}.")

    return {
        "counts": counts,
        "body_total": body_total,
        "reference_total": reference_total,
        "total": total,
        "captions": caption_counts,
        "paragraph_warnings": paragraph_warnings,
        "warnings": warnings,
        "errors": errors,
    }


def print_word_budget_audit(result: dict) -> None:
    print("WORD BUDGET AUDIT (visible-text tokenization; source not modified)")
    for name, target, maximum in WORD_BUDGETS:
        count = result["counts"][name]
        status = "WARNING" if count > target else "PASS"
        target_excess = max(0, count - target)
        upper_excess = max(0, count - maximum)
        print(f"{status}: {name}: {count} / target {target} / recommended upper {maximum}; target excess={target_excess}; upper-guidance excess={upper_excess}")
    print(f"Body subtotal (Blocks 1-7): {result['body_total']}")
    print(f"References subtotal: {result['reference_total']}")
    total_status = "WARNING" if result["total"] > 3500 else "PASS"
    print(f"{total_status}: Grand total: {result['total']} / target 3500 / recommended upper 4150; target excess={max(0, result['total'] - 3500)}; upper-guidance excess={max(0, result['total'] - 4150)}")
    for line_no, count in result["captions"]:
        status = "PASS" if 30 <= count <= 50 else "WARNING"
        print(f"{status}: Caption line {line_no}: {count} words (target 30-50, recommended upper 60)")
    for warning in result["warnings"]:
        if "paragraph advisory" in warning:
            print("WARNING: " + warning)
    for error in result["errors"]:
        print("FAIL: " + error)


def _set_run_font(run, name: str, size: float, *, bold: bool | None = None, italic: bool | None = None) -> None:
    run.font.name = name
    run.font.size = Pt(size)
    rpr = run._element.get_or_add_rPr()
    rfonts = rpr.rFonts
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.insert(0, rfonts)
    for key in ("ascii", "hAnsi", "eastAsia", "cs"):
        rfonts.set(qn(f"w:{key}"), name)
    if bold is not None:
        run.bold = bold
    if italic is not None:
        run.italic = italic


def _add_inline(paragraph, text: str, font_name: str, size: float, *, base_bold: bool = False, base_italic: bool = False, color: str | None = None) -> None:
    # Preserve citation/Markdown text while applying only the requested typography.
    text = LINK_RE.sub(lambda m: f"{m.group(1)} ({m.group(2)})", text)
    cursor = 0
    for match in INLINE_RE.finditer(text):
        if match.start() > cursor:
            run = paragraph.add_run(text[cursor:match.start()])
            _set_run_font(run, font_name, size, bold=base_bold, italic=base_italic)
            if color: run.font.color.rgb = __import__('docx').shared.RGBColor.from_string(color)
        token = match.group(0)
        if token.startswith(("**", "__")):
            body, bold, italic, code = token[2:-2], True, base_italic, False
        elif token.startswith("`"):
            body, bold, italic, code = token[1:-1], base_bold, base_italic, True
        else:
            body, bold, italic, code = token[1:-1], base_bold, True, False
        run = paragraph.add_run(body)
        _set_run_font(run, "Consolas" if code else font_name, size, bold=bold, italic=italic)
        if code:
            run.font.color.rgb = __import__('docx').shared.RGBColor(55, 65, 81)
        elif color:
            run.font.color.rgb = __import__('docx').shared.RGBColor.from_string(color)
        cursor = match.end()
    if cursor < len(text):
        run = paragraph.add_run(text[cursor:])
        _set_run_font(run, font_name, size, bold=base_bold, italic=base_italic)
        if color: run.font.color.rgb = __import__('docx').shared.RGBColor.from_string(color)


def _shade(cell, fill: str) -> None:
    tcpr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), fill)
    tcpr.append(shd)


def _no_row_split(row) -> None:
    trpr = row._tr.get_or_add_trPr()
    cant = OxmlElement("w:cantSplit")
    trpr.append(cant)


def _repeat_header(row) -> None:
    trpr = row._tr.get_or_add_trPr()
    tbl_header = OxmlElement("w:tblHeader")
    tbl_header.set(qn("w:val"), "true")
    trpr.append(tbl_header)


def _detect_font() -> tuple[str, bool]:
    if os.name == "nt":
        if Path(os.environ.get("WINDIR", r"C:\Windows"), "Fonts", "times.ttf").exists():
            return "Times New Roman", True
    else:
        fc = shutil.which("fc-match")
        if fc:
            result = subprocess.run([fc, "Times New Roman"], capture_output=True, text=True, check=False)
            if result.returncode == 0 and result.stdout.strip() and "DejaVuSans" not in result.stdout.replace(" ", ""):
                return "Times New Roman", True
    return "Liberation Serif" if os.name != "nt" else "Georgia", False


def _configure_document(doc: Document, font_name: str) -> None:
    section = doc.sections[0]
    section.page_width = Cm(21.0)
    section.page_height = Cm(29.7)
    section.top_margin = section.bottom_margin = Cm(2.0)
    section.left_margin = section.right_margin = Cm(2.0)
    section.header_distance = Cm(1.0)
    section.footer_distance = Cm(1.0)

    styles = doc.styles
    normal = styles["Normal"]
    normal.font.name = font_name
    normal.font.size = Pt(11)
    normal.paragraph_format.line_spacing = 1.15
    normal.paragraph_format.space_after = Pt(6)
    for name, size in (("Title", 18), ("Heading 1", 14), ("Heading 2", 12), ("Heading 3", 11)):
        style = styles[name]
        style.font.name = font_name
        style.font.size = Pt(size)
        style.font.bold = True
        style.paragraph_format.keep_with_next = True
        style.paragraph_format.space_before = Pt(8 if name != "Title" else 0)
        style.paragraph_format.space_after = Pt(6)
        style.paragraph_format.line_spacing = 1.15
        style.paragraph_format.widow_control = True
    for name in ("List Bullet", "List Number"):
        styles[name].font.name = font_name
        styles[name].font.size = Pt(11)
        styles[name].paragraph_format.space_after = Pt(3)
        styles[name].paragraph_format.line_spacing = 1.15
        styles[name].paragraph_format.widow_control = True

    footer = section.footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = footer.add_run()
    _set_run_font(run, font_name, 9)
    begin = OxmlElement("w:fldChar"); begin.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText"); instr.set(qn("xml:space"), "preserve"); instr.text = " PAGE "
    separate = OxmlElement("w:fldChar"); separate.set(qn("w:fldCharType"), "separate")
    placeholder = OxmlElement("w:t"); placeholder.text = "1"
    end = OxmlElement("w:fldChar"); end.set(qn("w:fldCharType"), "end")
    run._r.extend([begin, instr, separate, placeholder, end])


def _add_table(doc: Document, rows: list[list[str]], font_name: str, *, keep_whole: bool = False) -> None:
    if not rows:
        return
    col_count = max(len(row) for row in rows)
    table = doc.add_table(rows=1, cols=col_count)
    table.style = "Table Grid"
    table.autofit = False
    # Fixed content-aware widths fit the 170 mm A4 text area (6.69 in).
    widths = [0.92, 1.48, 1.16, 0.82, 2.31]
    widths = widths[:col_count] if col_count <= 5 else [6.69 / col_count] * col_count
    if col_count < 5:
        widths[-1] += 6.69 - sum(widths)
    for idx, width in enumerate(widths):
        table.columns[idx].width = Inches(width)
    table.rows[0]._tr.get_or_add_trPr()
    _repeat_header(table.rows[0]); _no_row_split(table.rows[0])
    for r_idx, cells in enumerate(rows):
        row = table.rows[0] if r_idx == 0 else table.add_row()
        _no_row_split(row)
        for c_idx in range(col_count):
            cell = row.cells[c_idx]
            cell.width = Inches(widths[c_idx])
            cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
            cell.text = ""
            para = cell.paragraphs[0]
            para.paragraph_format.space_after = Pt(2)
            para.paragraph_format.line_spacing = 1.0
            if keep_whole and r_idx < len(rows) - 1:
                # Keep Table 1 together when it fits; row-level cantSplit and
                # the repeated header remain the fallback for a taller table.
                para.paragraph_format.keep_with_next = True
            value = cells[c_idx] if c_idx < len(cells) else ""
            _add_inline(para, value, font_name, 9.5, base_bold=(r_idx == 0))
            for run in para.runs:
                run.font.size = Pt(9.5)
            if r_idx == 0:
                _shade(cell, "E8EEF2")
    doc.add_paragraph().paragraph_format.space_after = Pt(1)


def _set_paragraph_pagination(para, *, keep_together: bool = False) -> None:
    """Allow natural page splits; headings/visuals manage their own local grouping."""
    para.paragraph_format.keep_together = keep_together
    para.paragraph_format.widow_control = True


def _parse_inline_heading(line: str) -> tuple[int, str] | None:
    match = re.match(r"^(#{1,6})\s+(.+?)\s*#*\s*$", line.strip())
    if match:
        return len(match.group(1)), match.group(2)
    return None


def build_docx(markdown_path: Path = DEFAULT_INPUT, output_path: Path = DEFAULT_OUTPUT, *, repo_root: Path = ROOT) -> tuple[Path, str, list[str]]:
    markdown_path = markdown_path.resolve()
    output_path = output_path.resolve()
    if not markdown_path.is_file():
        raise ValidationError(f"Markdown input not found: {markdown_path}")
    if output_path.exists():
        raise ValidationError(f"Refusing to overwrite existing output: {output_path}. Preserve it and choose a new output path.")
    text = markdown_path.read_text(encoding="utf-8-sig")
    validate_markdown(text, repo_root=repo_root)
    budget = audit_word_budget(text)
    if budget["errors"]:
        raise ValidationError("WORD BUDGET VALIDATION FAILED\n" + "\n".join(budget["errors"]))
    font_name, font_available = _detect_font()
    doc = Document()
    _configure_document(doc, font_name)
    lines = text.splitlines()
    i = 0
    in_references = False
    inserted: list[int] = []
    notices: list[str] = []
    next_table_is_table1 = False
    while i < len(lines):
        line = lines[i]
        stripped = line.strip()
        if not stripped or stripped in {"---", "***", "___"}:
            i += 1; continue

        heading = _parse_inline_heading(line)
        if heading:
            level, title = heading
            plain_title = _md_plain(title).strip()
            if "References" == _md_plain(title).strip() or re.match(r"^6\.\s*References$", _md_plain(title).strip(), re.I):
                in_references = True
            style = "Title" if level == 1 else "Heading 1" if level == 2 else "Heading 2" if level == 3 else "Heading 3"
            para = doc.add_paragraph(style=style)
            _add_inline(para, title, font_name, {1:18,2:14,3:12}.get(level,11), base_bold=True)
            para.paragraph_format.keep_with_next = True
            para.paragraph_format.keep_together = True
            para.paragraph_format.widow_control = True
            i += 1; continue

        fig = FIGURE_RE.fullmatch(stripped)
        if fig:
            # The preceding short paragraph introduces this figure; keep it with the image.
            if doc.paragraphs:
                doc.paragraphs[-1].paragraph_format.keep_with_next = True
            number = int(fig.group(1)); rel = fig.group(2).replace("\\", "/")
            image_path = (repo_root / rel).resolve()
            if not image_path.is_file():
                raise ValidationError(f"Figure {number} image disappeared before insertion: {rel}")
            with Image.open(image_path) as im:
                width_px, height_px = im.size
            aspect = height_px / width_px
            width_in = min(6.69, 8.7 / aspect)
            para = doc.add_paragraph()
            para.alignment = WD_ALIGN_PARAGRAPH.CENTER
            para.paragraph_format.keep_together = True
            para.paragraph_format.keep_with_next = True
            para.paragraph_format.widow_control = True
            para.paragraph_format.space_after = Pt(2)
            para.add_run().add_picture(str(image_path), width=Inches(width_in))
            inserted.append(number)
            i += 1
            while i < len(lines) and not lines[i].strip(): i += 1
            if i < len(lines):
                cap = CAPTION_RE.fullmatch(lines[i].strip())
                if not cap or int(cap.group(1)) != number:
                    raise ValidationError(f"Figure {number} caption is missing or mismatched during conversion.")
                cp = doc.add_paragraph()
                cp.alignment = WD_ALIGN_PARAGRAPH.CENTER
                cp.paragraph_format.keep_together = True
                # The preceding image is kept with its caption. Do not chain
                # the caption to arbitrarily long explanatory prose.
                cp.paragraph_format.keep_with_next = False
                cp.paragraph_format.widow_control = True
                cp.paragraph_format.space_after = Pt(8)
                _add_inline(cp, f"Figure {number}. {cap.group(2)}", font_name, 9)
                i += 1
            continue

        if stripped.startswith("|") and i + 1 < len(lines) and _is_table_separator(lines[i+1].strip()):
            rows = [_pipe_cells(stripped)]
            i += 2
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append(_pipe_cells(lines[i].strip())); i += 1
            _add_table(doc, rows, font_name, keep_whole=next_table_is_table1)
            next_table_is_table1 = False
            continue

        if stripped.startswith("Table 1.") or re.match(r"^\*\*Table\s+\d+\.", stripped):
            # Keep Table 1's short introduction with its title and table.
            if doc.paragraphs:
                doc.paragraphs[-1].paragraph_format.keep_with_next = True
            para = doc.add_paragraph()
            para.paragraph_format.keep_with_next = True
            para.paragraph_format.keep_together = True
            _add_inline(para, stripped, font_name, 9, base_bold=True)
            next_table_is_table1 = _md_plain(stripped).casefold().startswith(TABLE1_TITLE.casefold())
            i += 1; continue

        if stripped.startswith("<!--"):
            i += 1; continue
        if re.match(r"^[-*+]\s+", stripped):
            para = doc.add_paragraph(style="List Bullet")
            _set_paragraph_pagination(para)
            _add_inline(para, re.sub(r"^[-*+]\s+", "", stripped), font_name, 11)
            i += 1; continue
        if re.match(r"^\d+[.)]\s+", stripped):
            para = doc.add_paragraph(style="List Number")
            _set_paragraph_pagination(para)
            _add_inline(para, re.sub(r"^\d+[.)]\s+", "", stripped), font_name, 11)
            i += 1; continue

        # Promote the two Section 5 inline labels to real subsection headings
        # without changing the Solar-authored explanatory prose.
        subsection = re.match(r"^\*\*(Psychiatric disease associations|Pharmacogenomic variability and individual responses)\.\*\*\s*(.*)$", stripped, re.I)
        if subsection:
            label = subsection.group(1).casefold()
            number = "5.1" if label == "psychiatric disease associations" else "5.2"
            title = "Psychiatric Disease Associations" if number == "5.1" else "Pharmacogenomic Variability and Individual Responses"
            heading_para = doc.add_paragraph(style="Heading 2")
            heading_para.paragraph_format.keep_with_next = True
            heading_para.paragraph_format.keep_together = True
            heading_para.paragraph_format.widow_control = True
            _add_inline(heading_para, f"{number} {title}", font_name, 12, base_bold=True)
            body = subsection.group(2)
            if body:
                body_para = doc.add_paragraph()
                _set_paragraph_pagination(body_para)
                _add_inline(body_para, body, font_name, 11)
            i += 1
            continue

        para = doc.add_paragraph()
        _set_paragraph_pagination(para)
        if in_references and REF_RE.match(stripped):
            para.paragraph_format.left_indent = Cm(0.55)
            para.paragraph_format.first_line_indent = Cm(-0.55)
            para.paragraph_format.space_after = Pt(3)
            para.paragraph_format.keep_together = False
            _add_inline(para, stripped, font_name, 10)
        else:
            _add_inline(para, stripped, font_name, 11)
        i += 1

    if sorted(inserted) != [1, 2, 3, 4]:
        raise ValidationError(f"Internal conversion check failed; inserted figures were {inserted}.")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    doc.core_properties.title = _md_plain(next((x[2:] for x in lines if x.startswith("# ")), "Evidence Report"))
    doc.core_properties.subject = "Solar-authored source formatted without changing report claims"
    doc.core_properties.author = ""
    fd, temp_name = tempfile.mkstemp(prefix=f".{output_path.stem}_", suffix=".docx", dir=output_path.parent)
    os.close(fd)
    temporary_docx = Path(temp_name)
    try:
        doc.save(temporary_docx)
        validate_docx(temporary_docx)
    except Exception:
        temporary_docx.unlink(missing_ok=True)
        raise
    if not font_available:
        notices.append(f"Times New Roman was not detected; document styles use fallback '{font_name}'.")
    notices.extend(budget["warnings"])
    try:
        pages = _rendered_page_count(temporary_docx)
    except ValidationError:
        temporary_docx.unlink(missing_ok=True)
        raise
    except Exception:
        temporary_docx.unlink(missing_ok=True)
        raise
    if pages is not None:
        if pages > 20:
            temporary_docx.unlink(missing_ok=True)
            raise ValidationError(f"Rendered DOCX exceeds 20 pages ({pages}); output removed.")
        notices.append(f"Rendered page count verified: {pages}.")
    else:
        notices.append("PAGE_COUNT_NOT_VERIFIED: Word and LibreOffice/soffice are unavailable; DOCX was structurally validated, but the 20-page limit remains unverified.")
    if output_path.exists():
        temporary_docx.unlink(missing_ok=True)
        raise ValidationError(f"Output appeared during conversion; refusing to overwrite: {output_path}")
    temporary_docx.replace(output_path)
    return output_path, font_name, notices


def _rendered_page_count(docx_path: Path) -> int | None:
    executable = shutil.which("soffice") or shutil.which("libreoffice")
    if executable:
        with tempfile.TemporaryDirectory(prefix="report_render_") as temp:
            result = subprocess.run([executable, "--headless", "--convert-to", "pdf", "--outdir", temp, str(docx_path)], capture_output=True, text=True, timeout=120)
            pdf = Path(temp) / (docx_path.stem + ".pdf")
            if result.returncode != 0 or not pdf.is_file():
                raise ValidationError("LibreOffice page-count render failed: " + (result.stderr.strip() or result.stdout.strip() or f"exit {result.returncode}"))
            data = pdf.read_bytes()
            return len(re.findall(rb"/Type\s*/Page\b", data))
    if os.name == "nt" and shutil.which("powershell"):
        ps_code = r'''param([Parameter(Mandatory=$true)][string]$DocumentPath)
$ErrorActionPreference = 'Stop'
$word = $null
$doc = $null
try {
  $word = New-Object -ComObject Word.Application
  $word.Visible = $false
  $word.DisplayAlerts = 0
  $doc = $word.Documents.Open($DocumentPath, $false, $true)
  $doc.Repaginate()
  [Console]::Out.WriteLine($doc.ComputeStatistics(2))
} finally {
  if ($doc -ne $null) { $doc.Close($false) }
  if ($word -ne $null) { $word.Quit() }
}'''
        with tempfile.TemporaryDirectory(prefix="report_word_check_") as temp:
            ps1 = Path(temp) / "count_pages.ps1"
            ps1.write_text(ps_code, encoding="utf-8")
            result = subprocess.run(["powershell", "-NoProfile", "-NonInteractive", "-ExecutionPolicy", "Bypass", "-File", str(ps1), "-DocumentPath", str(docx_path)], capture_output=True, text=True, timeout=120)
            if result.returncode != 0:
                raise ValidationError("Microsoft Word page-count validation failed: " + (result.stderr.strip() or result.stdout.strip() or f"exit {result.returncode}"))
            match = re.search(r"(?m)^\s*(\d+)\s*$", result.stdout)
            if not match:
                raise ValidationError("Microsoft Word returned no page count.")
            return int(match.group(1))
    return None


def validate_docx(path: Path) -> None:
    if not path.is_file():
        raise ValidationError(f"DOCX was not created: {path}")
    try:
        with zipfile.ZipFile(path) as package:
            bad = package.testzip()
            if bad:
                raise ValidationError(f"DOCX ZIP member is corrupt: {bad}")
            media = [n for n in package.namelist() if n.startswith("word/media/") and not n.endswith("/")]
            if len(media) != 4:
                raise ValidationError(f"DOCX must contain exactly four embedded figure files; found {len(media)}.")
            document_xml = package.read("word/document.xml").decode("utf-8")
            footer_xml = "\n".join(package.read(n).decode("utf-8") for n in package.namelist() if re.fullmatch(r"word/footer\d+\.xml", n))
            if "PAGE" not in footer_xml:
                raise ValidationError("Page-number field is missing from the DOCX footer.")
            if document_xml.count("<w:drawing") != 4:
                raise ValidationError(f"DOCX drawing count is not four: {document_xml.count('<w:drawing')}.")
        doc = Document(path)
    except ValidationError:
        raise
    except Exception as exc:
        raise ValidationError(f"DOCX cannot be opened/validated ({type(exc).__name__}): {exc}") from exc

    image_count = sum(1 for para in doc.paragraphs for run in para.runs if run._element.xpath(".//w:drawing"))
    if image_count != 4:
        raise ValidationError(f"DOCX object model contains {image_count} image-bearing runs, expected four.")
    normal_size = doc.styles["Normal"].font.size
    if normal_size is None or round(normal_size.pt, 2) != 11:
        raise ValidationError(f"Normal body style must be 11 pt; found {normal_size.pt if normal_size else 'unset'}.")
    # Ensure the default 11 pt text was actually retained in body paragraphs.
    body_sizes = [run.font.size.pt for para in doc.paragraphs for run in para.runs if run.text.strip() and run.font.size is not None]
    if body_sizes and 11 not in [round(x, 2) for x in body_sizes]:
        raise ValidationError("No 11 pt body runs were found in the generated DOCX.")


def main(argv: Iterable[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=DEFAULT_INPUT, help="Markdown report source (default: report/report_content.md).")
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT, help="DOCX output (default: report/report.docx).")
    parser.add_argument("--audit-word-budget", action="store_true", help="Audit word budgets and editorial length without creating or changing a DOCX.")
    args = parser.parse_args(argv)
    try:
        if not args.input.is_file():
            raise ValidationError(f"Markdown input not found: {args.input}")
        source = args.input.read_text(encoding="utf-8-sig")
        budget = audit_word_budget(source)
        print_word_budget_audit(budget)
        if args.audit_word_budget:
            if budget["errors"]:
                print("WORD BUDGET AUDIT STATUS: FAIL")
                return 2
            print("WORD BUDGET AUDIT STATUS: WARNING" if budget["warnings"] else "WORD BUDGET AUDIT STATUS: PASS")
            if budget["warnings"]:
                print("Warnings are advisory; review them without padding or deleting required content.")
            return 0
        if budget["errors"]:
            raise ValidationError("WORD BUDGET VALIDATION FAILED\n" + "\n".join(budget["errors"]))
    except ValidationError as exc:
        print(f"WORD BUDGET AUDIT FAILED\n{exc}", file=sys.stderr)
        return 2
    try:
        out, font, warnings = build_docx(args.input, args.output, repo_root=ROOT)
    except ValidationError as exc:
        print(f"FORMATTER VALIDATION FAILED\n{exc}", file=sys.stderr)
        return 2
    print(f"DOCX created and structurally validated: {out.relative_to(ROOT) if out.is_relative_to(ROOT) else out}")
    print(f"Document font: {font}; body size: 11 pt; embedded figures: 4.")
    for notice in warnings:
        print("INFO: " + notice)
    if any(notice.startswith("PAGE_COUNT_NOT_VERIFIED:") for notice in warnings):
        print("FINAL STATUS: CONDITIONAL PASS (page count not verified)")
    else:
        print("FINAL STATUS: PASS (page count verified)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
