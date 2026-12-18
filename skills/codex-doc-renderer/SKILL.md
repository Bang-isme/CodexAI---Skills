---
name: "codex-doc-renderer"
description: "Use when the task involves reading, creating, or editing `.docx` documents, especially when formatting or layout fidelity matters; prefer `python-docx` plus the bundled `scripts/render_docx.py` for visual checks."
load_priority: on-demand
---

## TL;DR

Use this skill when the deliverable is a `.docx` and layout matters. Edit with `python-docx`. Visually inspect pages when the tools exist. Do not install packages unless the user asks.

## When to use

- Read or edit a `.docx` whose tables, headings, or pagination matter.
- The user asked for `$docx` or `$codex-doc-renderer`, or to check how the pages look.

A Markdown note or a chat summary is not this skill.

## Workflow

1. Edit headings, styles, tables, and lists with `python-docx`. Keep the template's styles when the file already has them. Do not restyle a document to a new theme for a wording change.
2. If `soffice` and `pdftoppm` exist, convert DOCX to PDF to PNGs and inspect the pages. Or run `scripts/render_docx.py` when `pdf2image` and Poppler exist.
3. If those tools are missing, do not install them. Extract the changed text with `python-docx` and write: "Layout was not visually verified because <tool> is missing."
4. Re-read the paragraph you changed. Re-render when the edit can move a table, image, heading style, or page break. When the user asked to check the pages and the tools exist, inspect every page at 100% zoom.
5. Use `tmp/docs/` for intermediate files and delete them after approval. Write the final file under `output/doc/` when working in this repo.

## Example

A 7-column comparison on A4 with 1 inch margins overflows a body width of about 6.3 inches. Set `table.autofit = False`, assign inch widths that sum to the content width, and repeat the header row. Keep body text at 10.5pt or larger. Do not fix overflow by dropping type below 9pt or by clipping the last column.

A one-sentence change inside an existing styled paragraph: replace that run's text and re-read the paragraph. Do not rebuild the section styles.

## Dependencies

Do not install unless the user asks. Say which tool is missing and stop the visual check.

When the user asks to install:

```
uv pip install python-docx pdf2image
```

If `uv` is unavailable:

```
python -m pip install python-docx pdf2image
```

System tools, only after the user agrees:

```
# macOS
brew install libreoffice poppler

# Debian/Ubuntu
sudo apt-get install -y libreoffice poppler-utils
```

## Commands

DOCX to PDF:

```
soffice -env:UserInstallation=file:///tmp/lo_profile_$$ --headless --convert-to pdf --outdir $OUTDIR $INPUT_DOCX
```

PDF to PNGs:

```
pdftoppm -png $OUTDIR/$BASENAME.pdf $OUTDIR/$BASENAME
```

Bundled helper:

```
python scripts/render_docx.py /path/to/file.docx --output_dir /tmp/docx_pages
```

## Quality

- Consistent styles, margins, and heading levels. No default-template look on a file that already has a template, and no clipped text, broken tables, or overlapping runs.
- In code, replace U+2011 (non-breaking hyphen) when it breaks Word. Do not strip Vietnamese diacritics, typographic quotes, or dashes from prose the reader will see.
- Citations must be readable. Do not leave tool tokens or placeholder strings.
- No leftover temp files unless the user asks to keep them.
