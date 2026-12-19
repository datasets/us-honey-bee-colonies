# Fact sheet (for the fact check; excluded from DataHub sync)

```sh
python3 - <<'PY'
import csv, collections
r=[x for x in csv.DictReader(open('data/colonies-by-quarter.csv')) if x['state']=='United States' and x['colonies_lost']]
a=collections.defaultdict(int); n=collections.Counter()
for x in r: a[x['quarter'][:4]]+=int(x['colonies_lost']); n[x['quarter'][:4]]+=1
print({k: v for k, v in a.items() if n[k]==4})
g={x['quarter']: x for x in r}; print(g['2026-Q1']['colonies_lost'], g['2026-Q1']['colonies_start'], g['2025-Q1']['colonies_start'], int(g['2026-Q1']['colonies_start'])/int(g['2025-Q1']['colonies_start'])-1)
print(sorted(((int(x['colonies_lost']), x['quarter']) for x in r), reverse=True)[:6])
print([x['percent_lost'] for x in r if x['quarter'].endswith('Q1')])
s=[x for x in csv.DictReader(open('data/stressors-by-quarter.csv')) if x['state']=='United States' and x['quarter']>='2025']; print([(x['quarter'], x['varroa_mites'], x['pesticides']) for x in s])
PY
```

Expected: full-year losses 1.29-1.72 million (2015-2025 excl. 2019); 2026-Q1 lost 454,890; start 2,805,370 vs 2,639,300 (+6.3%); quarters above 2026-Q1: 2016-Q4 502,350, 2015-Q1 500,020, 2020-Q4 484,920, 2021-Q1 464,640 ("most since early 2021"); Q1 percent lost 12-18; varroa 21.8-28.3% in 2025-26.
