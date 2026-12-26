"""Build data/*.csv from the USDA NASS "Honey Bee Colonies" release zips in archive/releases/.
    python3 scripts/build.py        (standard library only)

  data/colonies-by-quarter.csv  operations with five or more colonies, by state and quarter: colonies at
                                the start of the quarter, maximum, lost, percent lost, added, renovated,
                                percent renovated
  data/stressors-by-quarter.csv percent of colonies affected by varroa mites, other pests and parasites,
                                diseases, pesticides, other and unknown causes, by state and quarter
Each annual release repeats the previous year's quarters; where quarters overlap, the latest release
(which may revise them) is kept. NASS symbols become empty cells, with the symbol in a flags column:
'-' zero, '(Z)' less than half the unit, '(X)' not applicable, '(D)' withheld, '(NA)' not available. The build stops if a
table's units row changes, a period cannot be read from the title, or a state-quarter repeats within a
release.
"""
import csv, glob, io, pathlib, re, zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
Q = {"January-March": 1, "April-June": 2, "July-September": 3, "October-December": 4}
COL_UNITS = ["(number)", "(number)", "(number)", "(percent)", "(number)", "(number)", "(percent)"]
COL_FIELDS = ["colonies_start", "colonies_max", "colonies_lost", "percent_lost", "colonies_added", "colonies_renovated", "percent_renovated"]
STR_FIELDS = ["varroa_mites", "other_pests_parasites", "diseases", "pesticides", "other", "unknown"]
SYMBOLS = {"-": "zero", "(Z)": "less than half the unit", "(X)": "not applicable", "(D)": "withheld", "(NA)": "not available"}


def fail(msg):
    raise SystemExit(f"build: {msg}")


MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]


def release_date(path):  # from the tables' first title line: "Honey Bee Colonies: Released August 3, 2026, by ..."
    zf = zipfile.ZipFile(path)
    n = next(x for x in zf.namelist() if x.endswith(".csv") and "all_tables" not in x)
    first = next(csv.reader(io.TextIOWrapper(zf.open(n), encoding="latin-1", newline="")))
    m = re.search(r"Released (\w+) (\d{1,2}), (\d{4})", first[2])
    if not m:
        fail(f"{path}: no release date")
    return f"{m[3]}-{MONTHS.index(m[1]) + 1:02d}-{int(m[2]):02d}"


cols, strs = {}, {}


def replace_quarter(target, quarter):  # a later release replaces the whole quarter: a state it no longer lists is in its "Other States"
    for k in [k for k in target if k[0] == quarter]:
        del target[k]


for z in sorted(glob.glob(str(ROOT / "archive" / "releases" / "*.zip")), key=release_date):
    rel = release_date(z)
    zf = zipfile.ZipFile(z)
    for n in zf.namelist():
        if not n.endswith(".csv") or "all_tables" in n:
            continue
        rows = list(csv.reader(io.TextIOWrapper(zf.open(n), encoding="latin-1", newline="")))
        titles = [r[2] for r in rows if len(r) > 2 and r[1] == "t"]
        title = " ".join(titles)
        five = "Five or More Colonies - States and United States" in title.replace("\x96", "-")
        if not five:
            continue
        kind = "colonies" if "Lost, Percent Lost, Added" in title else "stressors" if "Colony Health Stressors" in title else None
        if not kind:
            continue
        m = re.search(r"(January-March|April-June|July-September|October-December),? (\d{4})", title)
        if not m:
            fail(f"{n} in {z}: no period in title {title[-80:]}")
        quarter = f"{m[2]}-Q{Q[m[1]]}"
        units = [r for r in rows if len(r) > 1 and r[1] == "u"]
        if kind == "colonies" and [u.strip() for u in units[0][3:10]] != COL_UNITS:
            fail(f"{n}: units changed {units[0]}")
        fields = COL_FIELDS if kind == "colonies" else STR_FIELDS
        target = cols if kind == "colonies" else strs
        replace_quarter(target, quarter)
        seen = set()
        for r in rows:
            if len(r) < 3 or r[1] != "d":
                continue
            state = re.sub(r"\s*\d+/$", "", r[2].strip())
            if not state:
                continue  # blank spacer rows
            if state in seen:
                fail(f"{n}: repeated {state}")
            seen.add(state)
            row = {"quarter": quarter, "state": state, "release": rel}
            flags = []
            for f, v in zip(fields, r[3:3 + len(fields)]):
                v = v.strip()
                if v == "":
                    row[f] = ""
                elif v in SYMBOLS or f"({v})" in SYMBOLS:  # some releases drop the parentheses ('Z')
                    row[f] = ""
                    flags.append(f"{f}: {SYMBOLS.get(v) or SYMBOLS[f'({v})']}")
                else:
                    float(v)
                    row[f] = v
            row["flags"] = "; ".join(flags)
            target[(quarter, state)] = row  # later releases overwrite earlier ones


def write(name, d, fields):
    rows = sorted(d.values(), key=lambda r: (r["quarter"], r["state"] != "United States", r["state"]))
    with open(ROOT / "data" / name, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["quarter", "state", *fields, "flags", "release"], lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print(f"data/{name}: {len(rows)} rows, {rows[0]['quarter']} to {rows[-1]['quarter']}")


write("colonies-by-quarter.csv", cols, COL_FIELDS)
write("stressors-by-quarter.csv", strs, STR_FIELDS)
