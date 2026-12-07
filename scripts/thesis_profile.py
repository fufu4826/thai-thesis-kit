"""University profiles: every layout value that differs between Thai universities.

A profile is a JSON file in ../profiles (or any path). It only needs the keys
that differ from DEFAULTS below; everything else is inherited. A profile may
also name a parent with "extends": "<other profile id>".

    from thesis_profile import load_profile
    P = load_profile("snru-computer")          # id in ../profiles
    P = load_profile("C:/work/my-uni.json")    # or a path

build_thesis.py records the profile it used inside the .docx (core property
"category"), so finalize_thesis.py and check_thesis.py pick the same profile
without being told.
"""
import copy, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL = os.path.dirname(HERE)
PROFILES = os.path.join(SKILL, "profiles")
MARK = "thai-thesis-kit profile="
DEFAULT_ID = "snru-computer"

DEFAULTS = {
    "id": "default",
    "name": "Thai academic book (generic defaults)",
    "font": {
        "name": "TH SarabunPSK",
        "accepted": ["TH SarabunPSK", "TH Sarabun PSK"],
        "symbol": "Times New Roman",   # glyphs the Thai font lacks, and equations
        "files": [
            "%LOCALAPPDATA%\\Microsoft\\Windows\\Fonts\\THSarabunPSK Regular.ttf",
            "C:\\Windows\\Fonts\\THSarabunPSK.ttf",
            "C:\\Windows\\Fonts\\THSarabun.ttf",
            "C:\\Windows\\Fonts\\THSarabunNew.ttf",
        ],
        "equation_size": 11,
    },
    # twips (1 inch = 1440). A4.
    "page": {"top": 2160, "left": 2160, "right": 1440, "bottom": 1440, "header": 1020, "footer": 720},
    "sizes": {
        "body": 16, "chapter": 20, "h2": 18, "h3": 16,
        "front_title": 18,      # บทคัดย่อ, กิตติกรรมประกาศ
        "list_title": 20,       # สารบัญ, สารบัญตาราง, สารบัญภาพ, คำนำ
        "back_title": 20,       # บรรณานุกรม, ประวัติผู้จัดทำ
        "appendix_title": 18,
    },
    "indent": {"first": 720, "level3": 1440},
    "page_numbers": {
        # format: upperRoman | lowerRoman | thaiLetters | decimal ; position: header-right | footer-center | ...
        "front": {"format": "upperRoman", "position": "footer-center"},
        "body": {"position": "header-right"},
        "hide_on_chapter_first_page": True,
    },
    "labels": {
        "chapter": "บทที่",
        "figure": "ภาพที่",
        "table": "ตารางที่",
        "source": "ที่มา :",
        "where": "เมื่อ",
        "where_is": "คือ",
        "toc": "สารบัญ",
        "lot": "สารบัญตาราง",
        "lof": "สารบัญภาพ",
        "page": "หน้า",
        "continued": "(ต่อ)",
        "abstract": "บทคัดย่อ",
        "abstract_en": "ABSTRACT",
        "keywords": "คำสำคัญ :",
        "keywords_en": "Keywords:",
        "acknowledgement": "กิตติกรรมประกาศ",
        "preface": "คำนำ",
        "references": "บรรณานุกรม",
        "appendix": "ภาคผนวก",
        "bio": "ประวัติผู้จัดทำ",
    },
    # numbering of appendix letters
    "appendix_letters": "กขคงจฉชซฌญฎฏฐฑฒณดตถทธนบปผฝพฟภมยรลวศษสหฬอฮ",
    "logo": None,
    # values used when content.json meta does not give them (may use {templates})
    "meta_defaults": {},
    "logo_width_cm": 2.36,
    # rows of the Thai abstract header: [label, template]
    "abstract_rows": [
        ["ชื่อเรื่อง", "{title_th_joined}"],
        ["ชื่อนักศึกษา", "{author_th}"],
        ["ชื่อปริญญา", "{degree_th}"],
        ["สาขาวิชา", "{program_th}"],
        ["อาจารย์ที่ปรึกษา", "{advisor}"],
        ["พ.ศ.", "{year_be}"],
    ],
    "abstract_en_rows": [
        ["Title", "{title_en_joined}"],
        ["Author", "{author_en}"],
        ["Degree", "{degree_en}"],
        ["Major", "{program_en}"],
        ["Advisor", "{advisor_en}"],
        ["Year", "{year_ce}"],
    ],
    "abstract_label_width": 2160,
    "acknowledgement_signature": "{author_th}",
    # cover pages: list of pages; each page is a list of blocks
    # {"y": points from the top of the page or null, "lines": [line, ...]}
    # line = {"text": template, "size": 16, "bold": true, "align": "center", "left": 0}
    #        or null for an empty line. A template ending in [] repeats once per
    #        list item, e.g. "{title_th[]}". "|upper" makes it upper case.
    "covers": [],
    "cover_logo_top": 108,
    "line_heights": {"16": 21.0, "18": 23.6, "20": 26.3, "22": 28.8},
    "logo_line": 85.5,
    "appendix_title_y": 419.0,     # where "ภาคผนวก ก" sits on its divider page
    "appendix_part_y": 364.1,      # where the single "ภาคผนวก" divider sits
}


def _merge(base, over):
    out = copy.deepcopy(base)
    for k, v in over.items():
        if isinstance(v, dict) and isinstance(out.get(k), dict):
            out[k] = _merge(out[k], v)
        else:
            out[k] = copy.deepcopy(v)
    return out


def _path(ref):
    if os.path.isfile(ref):
        return os.path.abspath(ref)
    cand = os.path.join(PROFILES, ref if ref.endswith(".json") else ref + ".json")
    if os.path.isfile(cand):
        return cand
    raise SystemExit(f"profile not found: {ref} (looked in {PROFILES})")


def load_profile(ref=None):
    ref = ref or DEFAULT_ID
    path = _path(ref)
    data = json.load(open(path, encoding="utf-8"))
    parent = data.pop("extends", None)
    base = load_profile(parent) if parent else DEFAULTS
    prof = _merge(base, data)
    prof["_path"] = path
    prof["_dir"] = os.path.dirname(path)
    return prof


def asset(prof, rel):
    """resolve a path from a profile: absolute, next to the profile, or in the skill"""
    if not rel:
        return None
    for c in (rel, os.path.join(prof["_dir"], rel), os.path.join(SKILL, rel)):
        if os.path.isfile(c):
            return os.path.abspath(c)
    return None


def profile_ref(prof):
    """what build_thesis.py stores in the docx: the id for a bundled profile,
    otherwise the profile's path (Word limits the property to 255 chars)"""
    if os.path.dirname(prof["_path"]) == os.path.abspath(PROFILES):
        return prof["id"]
    path = prof["_path"]
    if len(MARK + path) > 255:
        print("note: profile path too long to record in the docx; pass --profile to finalize/check")
        return prof["id"]
    return path


def profile_from_docx(document, override=None):
    """the profile recorded by build_thesis.py, unless one is given"""
    if override:
        return load_profile(override)
    cat = document.core_properties.category or ""
    if cat.startswith(MARK):
        ref = cat[len(MARK):]
        try:
            return load_profile(ref)
        except SystemExit:
            pass
    return load_profile(DEFAULT_ID)


def fill(template, meta):
    """'{key}' -> meta[key]; '{key|upper}' upper-cased. Missing keys stay visible as <key>."""
    def rep(m):
        key, _, flt = m.group(1).partition("|")
        val = meta.get(key)
        val = f"<{key}>" if val is None else str(val)
        return val.upper() if flt == "upper" else val
    return re.sub(r"\{([^{}\[\]]+)\}", rep, template)


def expand(template, meta):
    """a template with '[]' yields one string per list item"""
    m = re.search(r"\{([a-z_]+)\[\](\|upper)?\}", template)
    if not m:
        return [fill(template, meta)]
    items = meta.get(m.group(1)) or []
    if isinstance(items, str):
        items = [items]
    out = []
    for it in items:
        s = it.upper() if m.group(2) else it
        out.append(fill(template[:m.start()] + s + template[m.end():], meta))
    return out


def meta_view(meta, prof=None):
    """meta plus the profile's meta_defaults plus derived keys usable in templates"""
    v = dict(meta)
    for k in ("title_th", "title_en", "title_en_upper"):
        if isinstance(v.get(k), list):
            v[k + "_joined"] = " ".join(v[k])
    v.setdefault("title_en_upper", v.get("title_en"))
    if "title_en_upper" in v and isinstance(v["title_en_upper"], list):
        v["title_en_upper_joined"] = " ".join(v["title_en_upper"])
    v.setdefault("advisor_en", v.get("advisor", ""))
    if "degree_th" in v and "program_th" in v:
        v.setdefault("degree_line", f"ปริญญา{v['degree_th']} สาขาวิชา{v['program_th']}")
    for k, t in ((prof or {}).get("meta_defaults") or {}).items():
        if v.get(k) in (None, ""):
            v[k] = fill(t, v) if isinstance(t, str) else t
    return v
