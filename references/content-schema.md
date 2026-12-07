# content.json schema and how to write each part

Paths (images, photo, logo, profile) are relative to the folder of content.json.
Words printed by the builder itself (บทที่, ภาพที่, สารบัญ, บรรณานุกรม...), sizes,
margins and cover layout come from the **profile** (see `profiles.md`); the
examples below use the default profile `snru-computer`.
Inline markup in any text field: `**bold**`, `*italic*` (use italics for
journal/book titles in references and for scientific names).

## Top level

```json
{
  "meta": {...}, "abstract": {...}, "abstract_en": {...} (optional),
  "acknowledgement": ["para", ...],
  "chapters": [ {...} x5 ], "references": {"thai": [...], "english": [...]},
  "appendices": [ {...} ], "bio": {...}
}
```

## meta

| key | example | notes |
|---|---|---|
| title_th | `["การเปรียบเทียบประสิทธิภาพโครงข่ายประสาทคอนโวลูชัน", "สำหรับการจำแนกโรคใบข้าวด้วยกลไกความสนใจ"]` | list = cover lines. Break at a phrase boundary; each line must fit at 22 pt (≈ 45 Thai chars max) |
| title_en | `["A Comparative ...", "..."]` | title case, outer cover only |
| title_en_upper | `["A COMPARATIVE ...", ...]` | English inner cover, ALL CAPS, ≤ ~38 chars per line |
| author_prefix_th | `"นาย"` / `"นางสาว"` | used on approval page only |
| author_th | `"สมชาย ใจดี"` | without prefix (covers, abstract) |
| author_en | `"SOMCHAI JAIDEE"` | |
| student_id | `"64XXXXXXXXX"` | Thai inner cover, under the name |
| degree_th | `"วิทยาศาสตรบัณฑิต"` | |
| program_th / program_en | `"เทคโนโลยีคอมพิวเตอร์และดิจิทัล"` / `"COMPUTER AND DIGITAL TECHNOLOGY"` | |
| university_th / faculty_th / university_en | `"มหาวิทยาลัยราชภัฏสกลนคร"`, `"คณะวิทยาศาสตร์และเทคโนโลยี"`, `"SAKON NAKHON RAJABHAT UNIVERSITY"` | |
| year_be / year_ce | `"2569"` / `"2026"` | |
| exam_date_th | `"24 เดือน กันยายน พ.ศ. 2569"` | printed after "เมื่อ วันที่ " |
| advisor | `"อาจารย์ ดร.สมหญิง ตัวอย่าง"` | full academic title, no abbreviation (ผศ. -> ผู้ช่วยศาสตราจารย์) |
| chair | `"ผู้ช่วยศาสตราจารย์ ดร...."` | ประธานหลักสูตร |
| profile | `"snru-computer"` or `"my-uni.json"` | which layout profile to use (else `--profile`, else snru-computer) |
| optional | `project_type_th` ("โครงงานคอมพิวเตอร์"), `project_type_en`, `cover_statement`, `advisor_label`, `logo`, `degree_en`, `advisor_en` | defaults come from the profile's `meta_defaults` |
| covers | list of cover pages, same format as profile `covers` | only to override the profile's covers for one book |

Any other key you add to meta can be used in the profile's cover and
abstract templates as `{key}`.

## abstract / acknowledgement

```json
"abstract": {"paragraphs": ["...", "..."], "keywords": ["กลไกความสนใจ", "CNN", ...]},
"acknowledgement": ["...", "..."]
```
Abstract (one page): objective(s) -> data/method -> main numeric results ->
conclusion. Keywords 3-5; the builder sorts Thai ก-ฮ then English a-z.
Acknowledgement: thank advisor (full title), chair/committee, data owner,
family; the builder signs it with the author name on the right.

`abstract_en` (same shape) adds an English ABSTRACT page after the Thai one,
for universities that require it. Its header rows come from the profile's
`abstract_en_rows`; keywords are printed in the given order.

## chapters

```json
{"number": 1, "title": "บทนำ", "blocks": [ ... ]}
```
Typical 5-chapter set (this is the SNRU computer-project set; follow the
user's own manual when it differs - some programs use different chapter
names, 3 or 6 chapters, or put research questions/hypotheses in chapter 1):

- **บทที่ 1 บทนำ**: 1.1 หลักการและเหตุผล, 1.2 วัตถุประสงค์ (each objective an
  `h3` "1.2.1 เพื่อ..."), 1.3 ขอบเขตของโครงงาน (h3 subsections: data,
  evaluation, tools), 1.4 วิธีการดำเนินงาน (numbered `list`), 1.5
  แผนการดำเนินงาน (Gantt `table`), 1.6 ประโยชน์ที่ได้รับ (h3 items).
  Objectives come before scope.
- **บทที่ 2 เอกสารและงานวิจัยที่เกี่ยวข้อง**: theory sections with figures
  (each with `source`), tools/software, 2.x งานวิจัยที่เกี่ยวข้อง (summarise
  4-6 studies: who, year, method, result).
- **บทที่ 3 วิธีการดำเนินงาน**: data preparation, model/system design,
  training settings, evaluation metrics (equations + `where`), UI design.
- **บทที่ 4 ผลการดำเนินงาน**: result tables, charts, confusion matrices,
  screenshots of the system; describe each figure/table in text.
- **บทที่ 5 สรุปผลและข้อเสนอแนะ**: 5.1 สรุปผล (answer each objective), 5.2
  อภิปรายผล (why results came out so, compare with related work), 5.3
  ปัญหาและอุปสรรค, 5.4 ข้อเสนอแนะ.

Chapters 2-5 usually open with one intro paragraph before the first h2.
The TOC lists chapters and x.y headings (not x.y.z).

### block types

| type | fields | renders as |
|---|---|---|
| `h2` | `text` "1.1 หลักการและเหตุผล" | 18 bold, flush left, one blank line above (not at chapter start), in TOC |
| `h3` | `text` "1.2.1 เพื่อ..." | 16 bold, indent 0.5"; following paragraphs indent 1" |
| `p` | `text`, optional `first` (twips) | 16 regular, thai-distributed, first-line indent 720 (1440 under an h3) |
| `list` | `items`, `style` "number"/"dash", `indent` | one paragraph per item "1. ..."; wrapped lines return to margin |
| `item` | `label` (bold lead-in), `text` | e.g. label "1) Accuracy" + description |
| `figure` | `image`, `caption`, `source` (or null), `width_cm` (≤14.6) / `height_cm` | blank, centred image, "**ภาพที่ x.y** caption", optional "ที่มา : ...", blank; numbered per chapter, added to สารบัญภาพ |
| `table` | `caption`, `header` (one row) or `header_rows`, `rows`, `widths` (twips, total ≤ 8306), `align` per column, `merge` [[r1,c1,r2,c2]...] (row index counts header rows), `grid` true = all borders (Gantt), `source`, `keep_together` (default true) | blank, caption left above, table, blank. Cell `"<->"` draws a double arrow (Gantt), `"**x"` makes the cell bold |
| `equation` | `lhs`, `num`, `den` (fraction) or `text` (whole equation; `lhs` is ignored then) | Times New Roman 11, centred, blank line above and below, kept on the page of the following "เมื่อ" block |
| `where` | `items` [[symbol, description], ...] | "เมื่อ" (regular) at the margin, tab, "sym คือ desc"; next items aligned at 0.5"; one blank line after |
| `blank` | - | one empty line (never stacks) |

Table details: cells covered by a `merge` are written as `""`. Two-row
header example (Gantt):
`"header_rows": [["กิจกรรม", "พ.ศ. 2569", "", "", ""], ["", "ม.ค.", "ก.พ.", "มี.ค.", "เม.ย."]]`,
`"merge": [[0,0,1,0], [0,1,0,4]]`. A totals row: `["**รวม", "**1,680", ...]`
(optionally merged across label columns). Tables and figures inside an
appendix are numbered with the letter: ตารางที่ ข.1, ภาพที่ ก.1.

Layout caution: a run of headings with no body text (e.g. 1.6.1-1.6.3) is
kept together with what follows, so after a big table the whole group
may jump to the next page and leave white space - give such items a short
sentence if the gap looks bad.

Conventions of the snru-computer profile, taken from an approved book (other
universities may differ - follow their manual):

- no English abstract page; equations are not numbered (refer to them as
  "ดังสมการต่อไปนี้" / "สมการข้างต้น")
- figures taken from elsewhere: `source` = "Author (year : ออนไลน์)" e.g.
  "Woo et al. (2018 : ออนไลน์)", "ศูนย์วิจัยกสิกรไทย (2568 : ออนไลน์)"; for
  printed books "Author (year : page)". The author's own diagrams,
  charts and screenshots have no source line (`source: null`)
- the last x.y.z items of 1.6 (or any list of objectives/benefits) may be
  headings without body text - that is fine
- appendix content uses `p`, `list`, `figure`, `table`; step titles such
  as "1. การเข้าสู่ระบบ" are plain `p` text (an `h3` would indent the body
  1"); avoid `h2` there, it would be added to the TOC
- Gantt: either one `"<->"` in the first month of a range plus a
  `merge` covering the months (arrow spans the merged width), or one arrow
  per month. Activity column ≈ 2900 twips, month columns ≥ 650 twips

Equations: keep them in Latin letters/digits/operators (`Accuracy = TP + TN / ...`).
Greek letters work (rendered in Times New Roman). Thai words inside an
equation are allowed but look better moved into the `where` block.

Avoid characters TH SarabunPSK lacks (arrows ← → ↔, ≤ ≥ in body text, emoji):
the builder falls back to Times New Roman automatically, but prefer Thai words.

## references

```json
"references": {"thai": ["ชื่อ นามสกุล. (2567). ชื่อเรื่อง. *ชื่อวารสาร*, 12(1), 1–10.", ...],
               "english": ["Hu, J., Shen, L., & Sun, G. (2018). Squeeze-and-excitation networks. In *Proceedings of ...* (pp. 7132–7141). https://doi.org/...", ...]}
```
APA 7. Thai list first (sorted ก-ฮ), then English (a-z) - sorting is done
for you. Every in-text citation "(Hu et al., 2018)" / "ธนพล รุ่งเรือง (2567)"
must have an entry and every entry must be cited. Same author+year twice ->
2567ก / 2567ข (2018a / 2018b), only when both exist.

## appendices

```json
[{"letter": "ก", "title": "คู่มือการใช้งานระบบ", "blocks": [ ...block types... ]}]
```
Figures inside are numbered "ภาพที่ ก.1". The builder creates the
"ภาคผนวก" divider page, a divider per appendix, then the content.

## bio

A value that needs two lines: add another row with an empty label `["", "..."]`.

```json
{"photo": "img/photo.png", "rows": [["ผู้จัดทำ", "นายสมชาย ใจดี"], ["วัน เดือน ปีเกิด", "..."],
 ["ที่อยู่", "..."], ["การศึกษา", "..."], ["E-mail", "..."], ["เบอร์โทรศัพท์", "..."]]}
```
