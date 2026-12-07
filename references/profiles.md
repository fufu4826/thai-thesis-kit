# University profiles

Every Thai university (often every faculty) has its own manual: margins,
font sizes, the words on the covers, how front-matter pages are numbered,
"บรรณานุกรม" or "เอกสารอ้างอิง", and so on. A **profile** holds those
values, so the same scripts can build a book for any university.

Profiles live in `profiles/<id>.json`. A profile can also sit in the user's
work folder and be named by path. It only needs the keys that differ from
the defaults in `scripts/thesis_profile.py` (`DEFAULTS`), and it can inherit
from another profile with `"extends": "<id>"`.

Bundled profiles:

| id | what it is |
|---|---|
| `snru-computer` | Sakon Nakhon Rajabhat University, computer project book (คณะวิทยาศาสตร์และเทคโนโลยี). Measured from a book the advisor approved. The default. |
| `example-generic` | A starting point with common Thai thesis values (front matter numbered ก ข ค, "เอกสารอ้างอิง", "ประวัติผู้วิจัย", no logo). It is **not** any real university's layout. |

## Choosing the profile

1. `--profile <id or path>` on `build_thesis.py`
2. otherwise `meta.profile` in content.json (an id, or a path relative to content.json)
3. otherwise `snru-computer`

`build_thesis.py` writes the profile into the .docx (core property
"category"), so `finalize_thesis.py` and `check_thesis.py` use the same one.
Give them `--profile` only for a .docx that was not built by this skill.

## Making a profile for a new university

Do this once per university/program, then reuse it.

1. Ask the user for their **manual** (คู่มือการจัดทำวิทยานิพนธ์/โครงงาน, PDF or
   Word) and, if possible, **one approved book** from their program. The
   manual says the rules; an approved book shows what advisors actually accept
   when the manual is vague. Read both. Never guess a value the user's
   manual states.
2. Copy `profiles/example-generic.json` to the work folder as `<uni>.json`
   (or to `profiles/` if it should ship with the skill) and fill it in using
   the table below.
3. Cover pages: measure the approved book. Open its PDF with PyMuPDF and print
   each text line's `bbox[1]` (distance from the top of the page in points)
   and font size; put those numbers in `covers[].y` and `size`. Use
   `scripts/compare_layout.py approved.pdf ours.pdf` after a first build to
   see what still differs.
4. Build a short test book (stage 1 content is enough), finalize, check, and
   compare the PDF with the approved book page by page. Adjust and repeat.
5. Fill in `"source"` with what the profile was made from (manual name and
   year), so the next person knows how far to trust it.

## Keys

| key | meaning | default |
|---|---|---|
| `id`, `name`, `source` | identifier, human name, where the values came from | |
| `extends` | id of a profile to inherit from | none |
| `font.name` | body font | `TH SarabunPSK` |
| `font.accepted` | names the checker accepts as the body font | `TH SarabunPSK`, `TH Sarabun PSK` |
| `font.symbol` | font for glyphs the Thai font lacks and for equations | `Times New Roman` |
| `font.files` | where to find the font file (glyph coverage checks) | Windows font folders |
| `font.equation_size` | equation size in pt | 11 |
| `page.top/left/right/bottom/header/footer` | margins in twips (1 inch = 1440, 1 cm = 567) | 2160/2160/1440/1440/1020/720 |
| `sizes.body/chapter/h2/h3` | pt | 16/20/18/16 |
| `sizes.front_title` | บทคัดย่อ, กิตติกรรมประกาศ | 18 |
| `sizes.list_title` | สารบัญ, สารบัญตาราง, สารบัญภาพ, คำนำ | 20 |
| `sizes.back_title` | บรรณานุกรม, ประวัติผู้จัดทำ | 20 |
| `sizes.appendix_title` | ภาคผนวก divider pages | 18 |
| `indent.first` / `indent.level3` | first-line indent of body text under x.y / under x.y.z (twips) | 720 / 1440 |
| `page_numbers.front.format` | `upperRoman`, `lowerRoman`, `thaiLetters` (ก ข ค), `decimal` | `upperRoman` |
| `page_numbers.front.position`, `page_numbers.body.position` | `header-right`, `header-center`, `footer-center`, `footer-right`... | `footer-center`, `header-right` |
| `page_numbers.hide_on_chapter_first_page` | no number on the first page of a chapter, bibliography, appendix | true |
| `labels.*` | every word the builder prints: `chapter` บทที่, `figure` ภาพที่, `table` ตารางที่, `source` ที่มา :, `where` เมื่อ, `where_is` คือ, `toc`, `lot`, `lof`, `page` หน้า, `continued` (ต่อ), `abstract`, `abstract_en`, `keywords`, `keywords_en`, `acknowledgement`, `preface`, `references`, `appendix`, `bio` | Thai SNRU wording |
| `logo`, `logo_width_cm` | cover logo (path relative to the profile, or `null` for none) | none, 2.36 |
| `meta_defaults` | values used when content.json meta leaves a key out; may use `{templates}` | `{}` |
| `abstract_rows`, `abstract_en_rows` | header rows above the abstract: `[label, template]` | SNRU rows |
| `abstract_label_width` | tab position of those rows (twips) | 2160 |
| `acknowledgement_signature` | template signed under the acknowledgement | `{author_th}` |
| `covers` | the cover / title / approval pages (below) | none |
| `cover_logo_top`, `logo_line`, `line_heights` | vertical metrics used to place cover lines (points) | SNRU measurements |
| `appendix_part_y`, `appendix_title_y` | vertical position of the appendix divider titles (points from the top) | 364.1, 419.0 |

## Cover templates

`covers` is a list of pages. Each page is a list of blocks; a block jumps to
height `y` (points from the top of the page, A4 = 842 pt) and prints its lines:

```json
"covers": [
  [ {"y": 214.5, "lines": [ {"text": "{title_th[]}", "size": 22, "bold": true} ]},
    {"y": 463.4, "lines": [ {"text": "{author_th}", "size": 20} ]},
    {"y": 646.8, "lines": [ {"text": "{cover_statement}", "size": 18},
                            {"text": "พ.ศ. {year_be}", "size": 18} ]} ]
]
```

- `{key}` takes `meta.key` from content.json (or `meta_defaults`).
- `{key[]}` repeats the line once per item of a list (title lines).
- `{key|upper}` upper-cases (English inner covers).
- Derived keys: `title_th_joined`, `title_en_joined`, `degree_line`
  ("ปริญญา{degree_th} สาขาวิชา{program_th}"), `advisor_en` (falls back to `advisor`).
- A line `{"blank": true, "size": 16}` is one empty line (cover pages may
  have several in a row; the body never does).
- Line options: `size` (default body size), `bold` (default true), `align`
  (`center` default, `left`, `right`), `left` indent in twips (signature lines).
- A missing meta key prints as `<key>` so it is easy to spot.
