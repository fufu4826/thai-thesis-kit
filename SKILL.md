---
name: thai-thesis-kit
description: Research and writing assistant for Thai university project books and theses (โครงงาน, ปริญญานิพนธ์, วิทยานิพนธ์, รายงานวิจัยฉบับเล่ม) for any university - from choosing a title and objectives, finding and verifying real references, planning methods and questionnaires (IOC, Cronbach's alpha, sample size, mean/S.D.), writing chapters 1-5 in formal Thai, handling advisor comments, to a submission-ready Word .docx and a matching PDF laid out by a per-university profile (margins, fonts, covers, approval page, abstract, TOC / list of tables / figures with real page numbers, bibliography, appendices, bio). Use whenever the user wants to plan, write, format, check or export a Thai academic book, mentions คู่มือวิทยานิพนธ์/คู่มือโครงงาน, บทที่ 1-5, สารบัญ, บรรณานุกรม, เอกสารอ้างอิง, TH SarabunPSK, their university's format, or wants a Word thesis turned into a PDF "ห้ามเพี้ยน" - even if they do not name a university.
---

# Thai thesis kit: research assistant + book builder

Two jobs in one skill:

1. **Research assistant** - help the user decide what to do and write it
   well: title, objectives, scope, literature with real verified sources,
   method, questionnaires and statistics, results, discussion, abstract,
   revisions after advisor comments, defence preparation. Read
   `references/research-guide.md` for this part.
2. **Book builder** - turn the content (one JSON file + images) into a Word
   book laid out exactly by the user's university **profile**, fill real page
   numbers, export a font-embedded PDF and check every rule automatically.
   The layout lives in the scripts and the profile; never format by hand.

## Files

| file | purpose |
|---|---|
| `scripts/build_thesis.py content.json out.docx [--profile id]` | builds every page from the JSON with the chosen profile |
| `scripts/finalize_thesis.py out.docx --pdf out.pdf` | Word-COM pass: fixes letter-stretched Thai lines, inserts "(ต่อ)" continuation headers, fills TOC/list page numbers, exports PDF with embedded fonts |
| `scripts/check_thesis.py out.docx out.pdf` | rule checks against the profile (fonts, sizes, bold, spacing, blank lines, margins, page numbers, stranded headings, ...) |
| `scripts/compare_layout.py ref.pdf out.pdf` | measures every role (cover lines, headings, captions, TOC, bibliography...) in two PDFs and prints the differences - use it to match an approved book |
| `scripts/research_stats.py` | Likert mean/S.D./level table, IOC, Cronbach's alpha, sample size |
| `scripts/word_probe.ps1 file.docx` | prints displayed/physical page of every paragraph (debugging pagination) |
| `scripts/thai_fonts.py` | `setup_matplotlib()` / `pil_font(size)` - charts and mock-ups in TH Sarabun PSK |
| `scripts/thesis_profile.py` | loads profiles; `DEFAULTS` lists every profile key |
| `profiles/*.json` | university profiles: `snru-computer` (default), `example-generic` (starting point for a new one) |
| `references/profiles.md` | **read when the user's university is not snru-computer** - how to make a profile from their manual and an approved book |
| `references/content-schema.md` | **read before writing content.json** - every key, every block type, how to write each chapter |
| `references/research-guide.md` | research and writing help, stage by stage; rules against invented references and data |
| `references/format-spec.md` | the snru-computer rules and why; also the general rules (blank lines, spacing, fonts) that every profile follows |

## Which university?

Ask early (in the first interview round). If a bundled profile matches, use
it. Otherwise ask for the university's manual and, if possible, one approved
book from the same program, and build a profile first
(`references/profiles.md`). Until the profile is confirmed, say clearly that
the layout follows `example-generic` and is not yet their university's.
Keep the profile in the work folder and point `meta.profile` at it.

## Requirements

Windows with Microsoft Word installed (finalize uses Word COM for true
pagination and PDF export), font TH SarabunPSK installed, Python with
`python-docx lxml pymupdf fonttools pillow` (`matplotlib` if you draw charts).

Word must not have the target file open. Before running finalize, check
`tasklist | grep -i winword`; if Word is open with the user's file, ask them
to save and close it - never kill Word or overwrite a file that may contain
their unsaved edits.

## Stages - the book is delivered in three rounds, not at once

A real project is submitted in steps, so ask (in the interview) which stage
the user is at and build only that stage. Keep one work folder per project
with `content.json`, `project_brief.md` (the approved interview summary,
decisions, sample-vs-real data) and the images; later stages **extend the same
content.json** instead of starting over, and re-use the approved brief.

| stage | what the user submits | content.json contains | notes |
|---|---|---|---|
| 1. เค้าโครง / หัวข้อ (proposal) | topic + outline for approval | `meta` + `chapters` with **only บทที่ 1** (1.1 หลักการและเหตุผล, 1.2 วัตถุประสงค์, 1.3 ขอบเขต, 1.4 วิธีการดำเนินงาน, 1.5 แผนการดำเนินงาน, 1.6 ประโยชน์ที่ได้รับ), kept short (about 3-6 pages) | offer 2-3 title options first if the title is not fixed; no results, no invented numbers |
| 2. บทที่ 1-3 (proposal exam) | ch. 1-3 for the proposal defence | `meta` + `chapters` 1-3 + `references` (what ch. 2 cites) | ch. 3 = planned method/design, written as plan ("จะ...") not as done results |
| 3. เล่มเต็ม | full book | everything: `abstract`, `acknowledgement`, `chapters` 1-5, `references`, `appendices`, `bio` | rewrite ch. 1-3 from future to past tense; fill ch. 4-5 only from real results or clearly flagged sample data |

`build_thesis.py` omits abstract / acknowledgement / references / bio
automatically when those keys are absent, so a stage 1-2 file is just a
smaller content.json (still covers + TOC + chapters). The checker was written
for the full book: for stages 1-2 ignore the findings about missing abstract,
acknowledgement, chapters 4-5, bibliography and bio, and fix the rest.
Name outputs by stage (`proposal_outline.docx`, `proposal_ch1-3.docx`,
`thesis_full.docx`) so earlier rounds are never overwritten. After each stage,
say what the next stage needs from the user (advisor comments, real data...).

## Workflow

1. **Interview first - do not write or build anything until the scope is
   clear.** Also ask which stage (see Stages) they need now; default to
   stage 1 for a new topic. The user often gives only a topic. Ask questions in rounds (use
   the structured question tool if the agent has one, otherwise numbered
   questions in chat; 3-5 per round, in Thai, each with a suggested default)
   and keep going until you can state the whole project back without guessing.
   Cover, in this order:
   - **What it is**: type of project (software/system, app, hardware/IoT,
     research/survey, other), problem being solved, target users, main
     features, tools/language/platform actually used.
   - **Scope & depth**: what is in/out, expected page count, whether there is
     a real working system, real data (survey, experiment, test results) or
     everything must be sample data; whether screenshots/diagrams exist or
     must be drawn.
   - **Method & evaluation**: development model (SDLC/ADDIE...), sample size
     and evaluation form (satisfaction questionnaire, test cases), statistics.
   - **University and format**: university, faculty, program, which profile
     (see "Which university?"); whether an English abstract is required.
   - **Front matter facts**: Thai/English title, author name + prefix +
     student ID (one or more people), advisor, program chair, department,
     exam date, academic year.
   - **References**: sources the user already has; otherwise say you will
     find real ones, verify each against its source page, and mark any you
     could not verify (see `references/research-guide.md`).
   Then write a short summary (title, objectives, features, chapter outline,
   data source, page estimate) and **get an explicit "ok" before step 2**.
   Never invent facts silently: if the user says "make up sample values" or
   is testing, invent plausible ones and say so in the summary.
2. **Read `references/content-schema.md`**, then write `content.json`
   (easiest: a small Python script `make_content.py` that builds the dict
   and dumps it with `ensure_ascii=False`, so long Thai text is easy to edit).
   Produce real images for figures (matplotlib diagrams/charts, PIL mock
   screenshots, or the user's images) - call `thai_fonts.setup_matplotlib()`
   first, otherwise Thai labels render as boxes. Every figure/table must be cited in
   the text before it appears ("ดังภาพที่ 2.1", "ดังตารางที่ 4.1").
3. Build, finalise, check (run from the work folder; `SK` = this skill's
   `scripts` folder as an absolute path):
   ```bash
   export PYTHONIOENCODING=utf-8
   python "$SK/build_thesis.py" content.json thesis.docx      # profile from meta.profile
   python "$SK/finalize_thesis.py" thesis.docx --pdf thesis.pdf
   python -W ignore "$SK/check_thesis.py" thesis.docx thesis.pdf
   ```
   finalize drives Word several times (pagination, page numbers, export) and
   takes roughly 3-8 minutes for a 40-70 page book - give the command a
   10-minute timeout and do not interrupt it.
4. If a rule fails, fix the **content** (too long title line, a missing
   glyph, an oversized image...) or the script, rebuild, re-check. Do not
   hand-patch the .docx afterwards - the next build would lose it, and
   manual edits are where blank-line/spacing errors come from.
5. The checker cannot see bad wrapping inside table cells: short tokens
   such as "เม.ย." or "กก./ไร่" need a column of about 650+ twips, and
   Thai words break oddly in narrow columns - look at every table.
6. Look at the PDF pages yourself (render thumbnails with PyMuPDF) - the
   checker catches rules, your eyes catch odd pictures, empty-looking pages
   and wording problems.
7. Open the finished DOCX and PDF for the user (`start "" file.pdf`).

## Editing an existing thesis instead of generating one

When the user hands you their own .docx, do not rebuild it. Edit it in
place with python-docx/OOXML following `references/format-spec.md` and the
values of their profile, then run `finalize_thesis.py thesis.docx --pdf
thesis.pdf --profile <id>` (page numbers + PDF) and `check_thesis.py
thesis.docx thesis.pdf --profile <id>`. Keep a backup copy first. The rules the user and advisor care about most:

- a blank line is exactly one empty paragraph (one Enter); never two in a row
  outside the covers/approval page
- paragraph spacing before/after is 0 everywhere; line spacing single
- body paragraphs: first-line indent, wrapped lines return to the left margin
- headings (sizes from the profile; snru-computer: chapter 20 bold centred;
  x.y 18 bold flush left with one blank line above; x.y.z 16 bold indented
  one tab)
- the PDF must look identical to Word: embed fonts, no white cell shading
  (it hides table borders), only the profile's font / symbol font visible

## Writing quality

The book is read by Thai academics. Write formal academic Thai (ภาษาเขียน),
consistent terms (pick one Thai term and keep the English in parentheses the
first time only), numbers consistent between abstract, chapter 4 tables and
chapter 5 summary, every in-text citation present in the bibliography and
vice versa (APA 7: Thai ชื่อ นามสกุล. (ปี). ...; English Surname, I. (year).),
unless the user's manual uses another style. Objectives in 1.2 must be
answered one-to-one in 5.1. Never invent references or results - see
`references/research-guide.md`.
