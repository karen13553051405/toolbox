"""Catalog pilot: read a client's file, check the drafts, write the delivery workbook.

  python3 _build/pilot.py read  report.txt work.json [--limit 100]
  python3 _build/pilot.py write work.json out.xlsx [--langs de,fr,es] [--skip etsy]

`read` accepts the Amazon All Listings report (.txt), a .csv/.tsv, or an .xlsx/.xlsm template.
Drafts are then filled into work.json (keys as in catalog_sample.COLS). `write` refuses to
produce a file while any row breaks a hard rule; softer doubts go to "Check before upload".
Keep client files outside the repo and delete them within 30 days of the pilot's end.
"""
import argparse, csv, io, json, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from catalog_sample import BANNED, _count_words

HID = re.compile("[\u00ad\u034f\u061c\u180e\u200b-\u200f\u2028-\u202e\u2060-\u2064\ufeff]")
PAT = {
 "before": r"item[ _-]?name(\[.*\])?(#1\.value)?|title|product[ _-]?(name|title)|listing title",
 "sku": r"seller[ _-]?sku|contribution_sku(#1\.value)?|item_sku|sku|variant sku",
 "asin": r"asin1?|merchant_suggested_asin(#1\.value)?",
 "brand": r"brand([ _-]?name)?(\[.*\])?(#1\.value)?|vendor",
}
LANGS = {"de": "Amazon.de", "fr": "Amazon.fr", "es": "Amazon.es"}
LIM = {"amazon": 75, "de": 75, "fr": 75, "es": 75, "hl": 125, "de_hl": 125, "fr_hl": 125, "es_hl": 125, "ebay": 80, "etsy": 140, "shopify": 255}

def clean(v): return re.sub(r"\s+", " ", HID.sub("", "" if v is None else str(v))).strip()

def grids(path):
    if path.lower().endswith((".xlsx", ".xlsm")):
        import openpyxl
        wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
        return [[list(r) for r in ws.iter_rows(values_only=True)] for ws in wb.worksheets]
    raw = open(path, "rb").read()
    for enc in (["utf-16"] if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else ["utf-8-sig", "cp1252", "latin-1"]):
        try: s = raw.decode(enc); break
        except UnicodeDecodeError: pass
    first = s.split("\n", 1)[0]
    if "\t" in first: return [[l.split("\t") for l in s.splitlines()]]
    return [list(csv.reader(io.StringIO(s), delimiter=";" if first.count(";") > first.count(",") else ","))]

def locate(g):
    best = None
    for i, row in enumerate(g[:12]):
        m = {}
        for j, v in enumerate(row):
            for k, p in PAT.items():
                if k not in m and re.fullmatch(p, clean(v), re.I): m[k] = j
        if "before" in m: best = (i, {**(best[1] if best else {}), **m})
    return best

def read(path, limit):
    found = []
    for g in grids(path):
        h = locate(g)
        if not h: continue
        i, m = h; head = [clean(v) for v in g[i]]; rows = []
        for r in g[i + 1:]:
            get = lambda k: clean(r[m[k]]) if k in m and m[k] < len(r) else ""
            if not get("before"): continue
            if not rows and get("sku").lower() == "abc123": continue  # Amazon's example row
            src = {head[j]: clean(v) for j, v in enumerate(r) if j < len(head) and head[j] and j not in m.values() and clean(v)}
            rows.append({"sku": get("sku"), "asin": get("asin"), "brand": get("brand"), "before": get("before"), "source": src,
                         **{k: "" for k in ("amazon", "hl", "ebay", "etsy", "shopify", "de", "de_hl", "fr", "fr_hl", "es", "es_hl", "flags")}})
        if len(rows) > len(found): found = rows
    if not found: raise SystemExit("No title column found. Ask the client which column holds the title.")
    return found[:limit], len(found)

def nums(t): return set(re.findall(r"\d+(?:[.,]\d+)?", t))

def check(rows, langs, skip):
    hard, seen = [], {}
    need = [k for k in ("amazon", "hl", "ebay", "etsy", "shopify") if k not in skip] + [x for l in langs for x in (l, l + "_hl")]
    for n, r in enumerate(rows, 1):
        who = f"row {n} ({r['sku'] or 'no SKU'})"; notes = []
        src = nums(r["before"] + " " + " ".join(r.get("source", {}).values()))
        for k in need:
            t = r[k]
            if not t:
                (notes if k in ("etsy", "hl") or k.endswith("_hl") else hard).append(f"{k} is empty" if k in ("etsy", "hl") or k.endswith("_hl") else f"{who}: {k} is empty")
                continue
            if t != clean(t): hard.append(f"{who}: {k} has stray spaces or hidden characters")
            if len(t) > LIM[k]: hard.append(f"{who}: {k} is {len(t)} characters, limit {LIM[k]}")
            if k not in ("ebay", "etsy", "shopify"):
                if BANNED & set(t): hard.append(f"{who}: {k} contains {' '.join(sorted(BANNED & set(t)))}")
                rep = [w for w, c in _count_words(t).items() if c > 2]
                if rep: hard.append(f"{who}: {k} repeats {', '.join(rep)}")
            if r["brand"] and k in ("amazon", "ebay", *langs) and not t.lower().startswith(r["brand"].lower()): notes.append(f"{k}: brand isn't first")
            if k == "etsy" and len(t.split()) >= 15: hard.append(f"{who}: etsy has 15 words or more")
            new = nums(t) - src
            if new: notes.append(f"{k}: {', '.join(sorted(new))} isn't in your data")
            if k in ("amazon", "ebay"):
                d = seen.setdefault((k, t.lower()), n)
                if d != n: notes.append(f"{k}: same title as row {d}")
        r["_notes"] = notes
    return hard, need

def write(rows, need, out):
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill, Alignment
    from openpyxl.utils import get_column_letter as L
    name = {"amazon": "Amazon title", "hl": "Item Highlights", "ebay": "eBay title", "etsy": "Etsy title", "shopify": "Shopify title"}
    for l, d in LANGS.items(): name[l] = d + " title"; name[l + "_hl"] = d + " highlights"
    cols = [("sku", "SKU"), ("asin", "ASIN"), ("before", "Your current title")] + [(k, name[k]) for k in need] + [("flags", "Check before upload")]
    wb = Workbook(); ws = wb.active; ws.title = "Titles"; ws.append([h for _, h in cols])
    for i, r in enumerate(rows, 2):
        note = " ".join(x for x in [r["flags"], "; ".join(r["_notes"])] if x)
        for j, (k, _) in enumerate(cols, 1):
            c = ws.cell(i, j); c.value = note if k == "flags" else r[k]
            if c.value: c.data_type = "s"       # a title starting with "=" stays text
            c.number_format = "@"; c.alignment = Alignment(wrap_text=True, vertical="top")
            if k == "flags" and note: c.fill = PatternFill("solid", fgColor="FFF3C4")
    for j, (k, _) in enumerate(cols, 1):
        c = ws.cell(1, j); c.font = Font(bold=True, color="FFFFFF"); c.fill = PatternFill("solid", fgColor="1F6F54")
        c.alignment = Alignment(wrap_text=True, vertical="center")
        ws.column_dimensions[L(j)].width = 18 if k in ("sku", "asin") else 44
    ws.freeze_panes = "B2"; ws.auto_filter.ref = ws.dimensions
    wb.save(out)

def main():
    p = argparse.ArgumentParser(); s = p.add_subparsers(dest="c", required=True)
    a = s.add_parser("read"); a.add_argument("src"); a.add_argument("out"); a.add_argument("--limit", type=int, default=100)
    a = s.add_parser("write"); a.add_argument("src"); a.add_argument("out"); a.add_argument("--langs", default="de,fr,es"); a.add_argument("--skip", default="")
    o = p.parse_args()
    if o.c == "read":
        rows, total = read(o.src, o.limit)
        json.dump(rows, open(o.out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(f"{len(rows)} of {total} products; {sum(len(r['before']) > 75 for r in rows)} titles over 75; {sum(not r['sku'] for r in rows)} without SKU; {sum(not r['brand'] for r in rows)} without brand")
    else:
        rows = json.load(open(o.src, encoding="utf-8"))
        hard, need = check(rows, [l for l in o.langs.split(",") if l], [k for k in o.skip.split(",") if k])
        if hard: raise SystemExit(f"{len(hard)} problems, nothing written:\n" + "\n".join(hard))
        write(rows, need, o.out)
        print(f"wrote {len(rows)} rows, {sum(bool(r['_notes'] or r['flags']) for r in rows)} flagged")

if __name__ == "__main__": main()
