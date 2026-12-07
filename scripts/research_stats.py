#!/usr/bin/env python3
"""Statistics that Thai project books and theses report, from CSV files.

  python research_stats.py likert answers.csv [--scale 5] [--json table.json]
  python research_stats.py ioc ratings.csv
  python research_stats.py alpha answers.csv
  python research_stats.py samplesize --population 1200 [--error 0.05]

likert   answers.csv: one row per respondent, one column per question, values
         1..scale. Prints mean, S.D. and the interpretation of every question
         and of the whole form. --json writes a ready `table` block for
         content.json (chapter 4).
ioc      ratings.csv: one row per question, one column per expert, values
         -1 / 0 / +1. IOC = sum / experts; a question passes at >= 0.50.
alpha    answers.csv as for likert (try-out group). Cronbach's alpha; the
         usual threshold is >= 0.70.
samplesize  Yamane (1967) and Krejcie & Morgan (1970) sample sizes.

The interpretation ranges are the common equal-width 5-level criteria
(4.51-5.00 มากที่สุด ... 1.00-1.50 น้อยที่สุด). If the user's program or
advisor uses other ranges, use theirs and say so in chapter 3.
Only standard library; S.D. is the sample standard deviation (n - 1).
"""
import argparse, csv, json, math, statistics, sys

LEVELS5 = [(4.51, "มากที่สุด"), (3.51, "มาก"), (2.51, "ปานกลาง"), (1.51, "น้อย"), (1.00, "น้อยที่สุด")]


def read_rows(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        rows = [r for r in csv.reader(f) if any(c.strip() for c in r)]
    header = rows[0]
    try:
        [float(c) for c in header if c.strip()]
        return [f"ข้อ {i + 1}" for i in range(len(header))], rows
    except ValueError:
        return header, rows[1:]


def numbers(rows):
    return [[float(c) for c in r] for r in rows]


def level(mean, scale):
    if scale != 5:
        width = (scale - 1) / scale
        k = min(int((mean - 1) / width), scale - 1)
        return f"ระดับ {k + 1} จาก {scale}"
    for lo, name in LEVELS5:
        if mean >= lo:
            return name
    return LEVELS5[-1][1]


def likert(a):
    names, rows = read_rows(a.csv)
    data = numbers(rows)
    cols = list(zip(*data))
    out = []
    for name, col in zip(names, cols):
        m = statistics.mean(col); sd = statistics.stdev(col) if len(col) > 1 else 0.0
        out.append([name, f"{m:.2f}", f"{sd:.2f}", level(m, a.scale)])
    allv = [v for r in data for v in r]
    m = statistics.mean(allv); sd = statistics.stdev(allv) if len(allv) > 1 else 0.0
    out.append(["**รวม", f"**{m:.2f}", f"**{sd:.2f}", "**" + level(m, a.scale)])
    print(f"n = {len(data)} respondents, {len(names)} questions")
    for r in out:
        print("\t".join(c.strip("*") for c in r))
    if a.json:
        block = {"type": "table", "caption": a.caption,
                 "header": ["รายการประเมิน", "x̄", "S.D.", "ระดับความพึงพอใจ"],
                 "rows": out, "widths": [4300, 1200, 1200, 1600], "align": ["left", "center", "center", "center"]}
        json.dump(block, open(a.json, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print("wrote", a.json)


def ioc(a):
    with open(a.csv, encoding="utf-8-sig", newline="") as f:
        rows = [r for r in csv.reader(f) if any(c.strip() for c in r)]
    # rows are questions; the first column may be the question label; a header row is skipped
    out = []
    for i, r in enumerate(rows):
        try:
            vals = [float(c) for c in r]; label = f"ข้อ {len(out) + 1}"
        except ValueError:
            try:
                label, vals = r[0], [float(c) for c in r[1:]]
            except ValueError:
                continue   # header row
        v = sum(vals) / len(vals)
        out.append((label, v))
        print(f"{label}\tIOC = {v:.2f}\t{'ใช้ได้' if v >= 0.5 else 'ต้องปรับปรุง'}")
    print(f"{sum(1 for _, v in out if v >= 0.5)}/{len(out)} questions pass (IOC >= 0.50)")


def alpha(a):
    _, rows = read_rows(a.csv)
    data = numbers(rows)
    k = len(data[0])
    item_var = sum(statistics.variance(col) for col in zip(*data))
    total_var = statistics.variance([sum(r) for r in data])
    al = k / (k - 1) * (1 - item_var / total_var) if total_var else float("nan")
    print(f"n = {len(data)}, items = {k}, Cronbach's alpha = {al:.3f}"
          f" ({'ผ่านเกณฑ์ >= 0.70' if al >= 0.7 else 'ต่ำกว่า 0.70'})")


def samplesize(a):
    N, e = a.population, a.error
    yam = math.ceil(N / (1 + N * e * e))
    chi = 3.841; P = 0.5
    km = math.ceil(chi * N * P * (1 - P) / (e * e * (N - 1) + chi * P * (1 - P)))
    print(f"population {N}, error {e}: Yamane n = {yam}; Krejcie & Morgan n = {km}")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("likert"); p.add_argument("csv"); p.add_argument("--scale", type=int, default=5)
    p.add_argument("--json"); p.add_argument("--caption", default="ผลการประเมินความพึงพอใจ")
    p = sub.add_parser("ioc"); p.add_argument("csv")
    p = sub.add_parser("alpha"); p.add_argument("csv")
    p = sub.add_parser("samplesize"); p.add_argument("--population", type=int, required=True)
    p.add_argument("--error", type=float, default=0.05)
    a = ap.parse_args()
    {"likert": likert, "ioc": ioc, "alpha": alpha, "samplesize": samplesize}[a.cmd](a)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
