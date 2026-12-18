---
name: codex-document-writer
description: Use for documents, reports, memos, guides, academic papers, or formal text that needs clear structure, reliable tone, formatting, and diagrams.
load_priority: on-demand
---

## TL;DR

Match the length to the document. Lead with the decision the reader must make. Load one structure reference, not the whole folder.

## Activation

Use for drafting or revising a document, report, memo, proposal, guide, handoff, email, academic paper, or other formal text. Also `$doc`, `$report`, `$write`, `$diagram`, `$báo-cáo`, "soạn tài liệu", "viết báo cáo".

Load `codex-reasoning-rigor` when the piece is a high-stakes decision. Load `codex-doc-renderer` when the deliverable is `.docx`.

## Rules

- Name the reader and the decision before choosing a structure.
- A memo, email, or chat answer is not a report. Do not add a risk matrix, figure numbers, or empty sections to make it look formal.
- Start with the outcome. Cut "it is important to note that", "in order to", and synonym stacking.
- A sentence that decides something names the actor, the action, and the result. Use a table or a fragment when that is easier to scan.
- Label what is verified, inferred, and unknown. Do not write "clearly", "obviously", "guaranteed", "always", or "never" without evidence.
- For a Vietnamese report, use natural UTF-8 and open `references/vietnamese-style.md`. A short Vietnamese note can follow `<Chủ thể> <hành động> <đối tượng> để <kết quả>`.
- A diagram must answer one question. Skip it when a sentence or a table is enough.
- No placeholder sections.

## Example

Weak: "It is important to note that the team should consider potentially looking into the checkout contrast issue to ensure a seamless experience."

Better: "Checkout body text is `#9CA3AF` on white, about 2.5:1. Set it to `#1A1C1E` (above 4.5:1) and add a 2px focus ring on Pay. Do not redesign the grid."

Vietnamese: "Chữ tổng tiền ở trang thanh toán đang dưới 4.5:1. Đổi màu chữ sang `#1A1C1E` và thêm vòng focus 2px cho nút Thanh toán. Giữ nguyên lưới."

## Load one file

1. Pick the reader and the decision.
2. Load the one structure file the router names. Leave the others closed.
3. The diagram table below is enough for a single diagram. Open `references/diagram-patterns.md` only when the type is missing from the table or the render fails.
4. Open `references/sentence-quality.md` or `references/tone-reliability.md` only when a draft is padded, vague, or overclaiming.
5. Open `references/formatting.md` only when headings, tables, or spacing are the task.

| Signal | Load |
| --- | --- |
| "báo cáo tiến độ", "progress report", "phân tích", "analysis", "đề xuất", "proposal", "sprint report", "release notes", "incident", "postmortem", "sự cố" | `references/report-structures.md` (the matching section only) |
| "đồ án", "assignment", "bài tập lớn", "luận văn" | `references/academic-report-patterns.md` |
| "memo", "update", "thông báo", "hướng dẫn", "guide", "handoff", "bàn giao" | `references/document-types.md` (the matching section only) |
| "README", "documentation" | `references/content-writing-patterns.md` |

## Diagram dispatch

Use Mermaid in a rendered document and ASCII in plain text. Put a title before the diagram. Split a diagram that would pass 15 nodes.

| Need | Mermaid |
| --- | --- |
| System architecture | `flowchart TB` |
| API interaction | `sequenceDiagram` |
| Database schema | `erDiagram` |
| Status transitions | `stateDiagram-v2` |
| Project timeline | `gantt` |
| Branch strategy | `gitGraph` |
| Feature breakdown | `mindmap` |
| Proportion | `pie` |
| Milestones | `timeline` |

## Before delivery

Memo, email, or short answer: the first lines state the decision and the ask. Stop there when that is the whole job.

Report: the first section answers the question, a claim that changes a decision names its source, comparisons are tables, each diagram has a caption, and a real risk has a severity and a mitigation. A deciding paragraph stays under about six lines. Vietnamese reports use the headings in `references/vietnamese-style.md`.
