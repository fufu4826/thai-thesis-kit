# Format specification (snru-computer profile + rules every profile follows)

Sources: คู่มือการจัดทำโครงงานคอมพิวเตอร์ (SNRU, คณะวิทยาศาสตร์และเทคโนโลยี),
advisor comments on a real book, and measurements of the approved final
PDF. Positions are PDF points from the top of an A4 page (842 pt high);
line pitch of single spacing in TH SarabunPSK: 16 pt = 21.0, 18 = 23.6,
20 = 26.3, 22 = 28.8.

## 1. Page

- A4; margins top 1.5", left 1.5", right 1", bottom 1" (twips 2160/2160/1440/1440)
- text width 8306 twips (14.65 cm) - images ≤ 14.6 cm, table widths ≤ 8306
- font TH SarabunPSK everywhere (set in docDefaults, Normal style, every run,
  headers/footers - otherwise Word falls back to theme fonts like
  BrowalliaNew for page numbers)
- every run carries both `w:b`+`w:bCs`, `w:i`+`w:iCs`, `w:sz`+`w:szCs`: Word
  draws Thai with the complex-script slot, so a run with only `w:b` shows
  Thai not bold
- Thai runs get `w:cs` and `w:lang w:bidi="th-TH"` so Word breaks lines on
  Thai word boundaries
- paragraph spacing before = after = 0, line spacing single, everywhere
- body alignment "thaiDistribute"; English-only paragraphs "both" (justify)

## 2. Blank lines

One blank line = one empty paragraph (pressing Enter once), same size as
the text. Never two blank lines in a row in the body. Blank lines appear:
after the chapter title; above every x.y heading (except the first heading
directly under the chapter title block); before and after every figure,
table and equation; between bibliography title and first entry; after
TOC/list titles. Never use spacing-before/after or manual page breaks to
create space (they make extra empty pages when text moves).

Exceptions - the cover and approval pages use fixed positions (see 6).

## 3. Headings and text

| element | size | weight | alignment / indent |
|---|---|---|---|
| "บทที่ N" + chapter title (2 lines) | 20 | bold | centred, new page, one blank after |
| x.y heading | 18 | bold | flush left, one blank above, keep with next |
| x.y.z heading | 16 | bold | first-line indent 720 (0.5") |
| body under x.y | 16 | regular | first line 720, wrap to margin |
| body under x.y.z | 16 | regular | first line 1440, wrap to margin |
| numbered list item | 16 | regular | typed "1. " with first-line indent, wrap to margin |
| figure caption | 16 | "ภาพที่ x.y" bold, title regular | centred below the image |
| table caption | 16 | "ตารางที่ x.y" bold, title regular | flush left above the table |
| ที่มา : ... | 16 | regular | under caption (figure centred / table left) |
| equation | Times New Roman 11 | regular | centred, blank line above & below |
| "เมื่อ" block | 16 | regular | "เมื่อ" at the margin + tab, items at 0.5"; blank line after |

Headings keep-with-next so they never sit alone at a page bottom.
Captions: figures numbered per chapter (ภาพที่ 2.3), appendix ภาพที่ ก.1.

## 4. Tables

- academic style: top, bottom and inside lines, no outer side lines (Gantt
  table: full grid)
- header rows bold centred, repeat as header row, rows cannot split
- the whole table kept on one page (keep-with-next on every row but last)
- no cell shading at all - white shading paints over the borders in PDF
  export (advisor saw header lines disappear)
- fixed layout, total width ≤ text width (wider tables stick out of the right margin)

## 5. Page numbers

- covers and approval: none
- front matter (abstract, acknowledgement, TOC, lists): upper-case Roman
  (I, II...) centred in the footer, starting at I on the abstract
- chapters → bio: Arabic at the top right (header), starting at 1 on
  chapter 1 and running continuously
- the first page of each chapter, the bibliography, the appendix divider and
  each appendix divider shows no number, nor does the first content page of
  each appendix (each is its own section, different first page), but all are counted
- no divider page before the bibliography (advisor removed it)
- the ประวัติผู้จัดทำ page does show its number (as in the approved book)

## 6. Front pages (measured from the approved book)

- logo 2.36 cm wide, top at 108 pt, centred
- outer cover: Thai title + English title 22 bold from y 214.5; author 20
  bold at 463.4; 4 lines 18 bold from 646.8 (statement / degree line /
  university / พ.ศ.)
- Thai inner cover: Thai title only, author + student ID (20 bold) at 463.4,
  footer block from 673.1
- English inner cover: ALL CAPS title 22 bold, author caps 20 at 432.0,
  "A COMPUTER PROJECT / SUBMITTED IN PARTIAL FULFILLMENT OF / THE
  REQUIREMENTS FOR THE DEGREE OF / BACHELOR OF SCIENCE IN ..." 18 bold from
  586.6, blank, university caps, year
- approval page 16 regular from 214.6: university, faculty, 2 blanks,
  "โครงงานคอมพิวเตอร์", prefix+name, 2 blanks, "เรื่อง", 2 blanks, title lines,
  2 blanks, approval statement, degree line, "เมื่อ วันที่ ...", blank,
  "อาจารย์ที่ปรึกษา" left, signature line and "(name)" centred in the right
  half, blank, "ประธานหลักสูตร..." left, line, "(name)"
- abstract: info rows (ชื่อเรื่อง, ชื่อนักศึกษา, ชื่อปริญญา, สาขาวิชา,
  อาจารย์ที่ปรึกษา, พ.ศ.) with a tab at 1.5" and hanging wrap, blank,
  "บทคัดย่อ" 18 bold centred, blank, paragraphs, blank, "**คำสำคัญ :** ..."
  (Thai ก-ฮ then English)
- กิตติกรรมประกาศ 18 bold centred, blank, paragraphs, blank, author right

## 7. TOC and lists

- titles สารบัญ / สารบัญตาราง / สารบัญภาพ 20 bold centred, blank line, then
  header row: "หน้า" bold at right (lists: "ตารางที่"/"ภาพที่" bold left too)
- main entries (บทคัดย่อ, กิตติกรรมประกาศ, สารบัญ..., บรรณานุกรม,
  ภาคผนวก, ประวัติผู้จัดทำ): bold text, dot leader NOT bold, page number bold
- chapter lines "บทที่ N ชื่อบท": bold, no dot leader, bold page number; one
  blank line before each chapter group
- x.y entries indented 0.5", regular, dot leader, regular number
- list entries "2.1 caption" indented 0.5" with hanging wrap, dot leader
- continuation pages repeat the title with "(ต่อ)", a blank line and the
  header row; bibliography continuation pages start with
  "บรรณานุกรม (ต่อ)" 20 bold centred + blank line (finalize inserts all of these)
- page numbers must equal the real Word pagination - finalize_thesis.py
  computes them with Word itself

## 8. Bibliography

- APA 7th; Thai entries first sorted ก-ฮ (leading vowels เแโใไ skipped),
  then English a-z letter by letter ignoring punctuation and '&'
- "บรรณานุกรม" 20 bold centred, blank line, entries with hanging indent 0.5"
- Thai entries thai-distributed, English justified; entries kept whole on
  one page; long URLs get zero-width break points so lines do not stretch
- lines that Word letter-spaces (a long unbreakable token on a justified
  line) are condensed slightly by finalize (-0.3 to -0.6 pt)

## 9. Appendix and bio

- "ภาคผนวก" divider: 18 bold centred at mid page (y ≈ 364)
- each appendix divider "ภาคผนวก ก" + title 18 bold centred (y ≈ 419), then
  the content starting with the same two-line title at the top + blank
- ประวัติผู้จัดทำ 20 bold centred, blank, photo 3 cm, blank, bold labels
  with tab at 1.5"

## 10. PDF export (must not drift from Word)

- export from Word itself (ExportAsFixedFormat, PDF, embed fonts, bitmap
  missing fonts, document structure tags) - never LibreOffice
- after export verify: every font embedded; only TH SarabunPSK (+ Times New
  Roman for equations/symbols) in visible text; table borders present; no
  near-empty pages; no letter-spaced lines; page count unchanged
- symbols missing from TH SarabunPSK (θ ↔ → ≤ ‖ ...) must be explicitly
  Times New Roman, otherwise Word picks Calibri/Cambria/Angsana
- Thai text inside OMML equations needs `w:cs` + cs font, otherwise it
  renders in AngsanaNew

## 11. Checklist the advisor actually comments on

- chapter first page shows a page number (wrong) 
- table/signature line sticking past the right margin
- TOC numbers not matching real pages, bold pattern of TOC entries
- double blank lines, spacing-before/after, 18 vs 16 headings
- figure numbers duplicated or cited wrong; captions identical to another
- citation in text but missing from bibliography
- hidden/stray text (e.g. typed text formatted white or hidden)
