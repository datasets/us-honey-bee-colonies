"""Download every USDA NASS "Honey Bee Colonies" release (zip of CSV tables) listed on ESMIS.
    python3 scripts/fetch.py        (standard library only)

https://esmis.nal.usda.gov/publication/honey-bee-colonies (and ?page=1) link one zip per annual release
(2016-2026). Writes archive/releases/<name>.zip and archive/sources.json (URLs, sizes, sha256, date).
Requests carry an identified User-Agent with a project contact; no personal details.
"""
import datetime, hashlib, json, pathlib, re, time, urllib.request

ARCHIVE = pathlib.Path(__file__).resolve().parent.parent / "archive"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
BASE = "https://esmis.nal.usda.gov"


def get(url):
    for attempt in range(1, 6):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=60) as r:
                return r.read()
        except Exception as e:  # noqa: BLE001 - retry network errors, then fail loudly
            if attempt == 5:
                raise SystemExit(f"fetch: {url}: {e}")
            time.sleep(10 * attempt)


links = set()
for page in ("", "?page=1"):
    html = get(f"{BASE}/publication/honey-bee-colonies{page}").decode("utf-8", "replace")
    links |= set(re.findall(r'href="(/sites/default/release-files/[^"]+\.zip)"', html))
if len(links) < 10:
    raise SystemExit(f"fetch: only {len(links)} release zips found")
(ARCHIVE / "releases").mkdir(exist_ok=True)
files = []
for path in sorted(links):
    body = get(BASE + path)
    if not body.startswith(b"PK"):
        raise SystemExit(f"fetch: {path} is not a zip")
    name = path.rsplit("/", 1)[1]
    (ARCHIVE / "releases" / name).write_bytes(body)
    files.append({"name": f"releases/{name}", "url": BASE + path, "bytes": len(body), "sha256": hashlib.sha256(body).hexdigest()})
    time.sleep(1)
meta = {"retrieved": datetime.date.today().isoformat(), "userAgent": UA, "files": files}
(ARCHIVE / "sources.json").write_text(json.dumps(meta, indent=2) + "\n")
print(f"{len(files)} releases")
