# Research help: from topic to defence

This is the "research assistant" half of the skill: what to help with
before and around the formatting. Every rule here protects the user from
something an examiner would catch.

## Never invent

- **References**: never write a reference you have not found. Search for real
  sources (ThaiJO, Google Scholar, DOI, publisher pages, university
  repositories), open them, and check author, year, title, journal, volume,
  pages and DOI/URL against the page. A reference you could not verify is
  either removed or marked for the user (`[ตรวจไม่พบ - โปรดตรวจสอบ]`) and
  listed in your report. Never pad the bibliography.
- **Results**: chapter 4 numbers come only from the user's real data or
  from data the user explicitly asked you to make up (and then you say so in
  the summary and in the files). Do not "round up" results or invent
  respondents.
- **Quotes and claims about a paper**: say only what the paper says.
  Summarise related work in your own words (who, year, method, result).

## Topic and title (stage 1)

- Ask what problem, for whom, and what will be built or studied. Offer 2-3
  titles: specific (what + for whom/where + with what), short enough for
  the cover line limit, no vague words ("การศึกษาเกี่ยวกับ...").
- Objectives: 2-4, each starting "เพื่อ..." and each measurable. Every
  objective must be answered one-to-one in 5.1, and each must be evaluated
  in chapter 3-4 (an objective with no evaluation is a common exam comment).
- Scope: who, what data, what features, what is out of scope, tools.

## Literature (chapter 2)

- Theory sections: only the theory the project actually uses, each with its
  source. Figures from elsewhere carry a ที่มา line.
- Related work: 4-8 studies, recent ones first (last 5 years when possible),
  each summarised in the same pattern; end with a short synthesis: what the
  studies have in common, the gap, and how this project differs.
- Cite in the text the way the profile's manual says (APA 7 author-year is
  the default: "สมชาย ใจดี (2567)" / "(Hu et al., 2018)").

## Method (chapter 3)

Pick what fits the project type and write it as a plan in stages 1-2 ("จะ..."),
as done in the full book.

- **System / app projects**: development model (SDLC, Waterfall, Agile,
  Prototype) with what was done in each phase; requirements; design (use
  case, ER diagram, data dictionary, flowchart/DFD, UI mock-ups); tools;
  testing (black-box test cases with expected/actual results); user
  evaluation.
- **Machine-learning projects**: dataset (source, size, classes, split),
  preprocessing, model(s), training settings, metrics with equations
  (accuracy, precision, recall, F1, confusion matrix), baseline to compare.
- **Survey / evaluation**: population and sample (size with Yamane or
  Krejcie & Morgan - `research_stats.py samplesize`), sampling method,
  instrument (5-level Likert questionnaire), content validity by 3 experts
  (IOC >= 0.50 - `research_stats.py ioc`), reliability on a try-out group
  (Cronbach's alpha >= 0.70 - `research_stats.py alpha`), statistics used
  (mean, S.D., and their equations in the `where` format), interpretation
  criteria (state the ranges in chapter 3).
- **Experimental / research**: variables, hypotheses, design, statistics
  (t-test, ANOVA, correlation) with the significance level.

## Results (chapter 4)

- Present in the order of the objectives. Each table/figure is introduced in
  the text before it ("ดังตารางที่ 4.1") and read out after it (the main
  numbers and what they mean), not just shown.
- Likert results: `research_stats.py likert answers.csv --json table.json`
  gives mean, S.D. and level per question plus the total, as a ready table
  block; describe the highest and lowest items.
- Screenshots of the working system with a short explanation each.

## Conclusion (chapter 5)

- 5.1 สรุปผล: one paragraph per objective, with the key numbers (the same
  numbers as the abstract and chapter 4).
- 5.2 อภิปรายผล: why the results came out so; compare with the related work
  in chapter 2 (agree/differ and why).
- 5.3 ปัญหาและอุปสรรค, 5.4 ข้อเสนอแนะ (for use, and for future work).

## Abstract

One page: background in one sentence, objective(s), method, main numeric
results, conclusion. Write it last, from the final chapter 4-5 numbers.
3-5 keywords. If the profile needs an English abstract, translate the
final Thai abstract; keep numbers identical.

## Writing Thai academic prose

- ภาษาเขียน: no "เรา", "ก็", "ได้ทำการ", "มีการ" chains, no exclamation, no
  spoken particles. Prefer short, direct sentences.
- One term per concept. Give English in parentheses at first use only.
- Numbers: same decimals throughout a table; units with a space ("12 คน").
- Do not translate proper names of software, models or libraries.

## Advisor comments and revisions

When the user brings comments (a list, a scanned page, comments in Word):
list each comment, say where and how you will change it, change
content.json (not the .docx), rebuild, and report comment by comment what
was done. Keep the previous outputs (name them by date/round).

## Defence

If asked, prepare: a 10-15 slide outline (problem, objectives, method,
results, conclusion, demo), likely examiner questions with short answers
grounded in the book, and a one-page summary.
