US beekeepers lost 1.3 million honey bee colonies in 2025 yet ended the year with 6% more than they started with. Colonies, colonies lost and colonies added in each state every quarter since 2015, with the share hit by varroa mites, pesticides and other stressors. From the US Department of Agriculture's National Agricultural Statistics Service (NASS).

This is a frozen snapshot of NASS's releases from 2016 to August 2026, retrieved on 19 December 2026 (see Upkeep).

## What stands out

- **Most losses are made good, but not every year.** Beekeepers lose 1.3 to 1.7 million colonies a year (full years 2015-2025, leaving out 2019) and split surviving colonies to rebuild. In 2025 they added more than they lost, and colonies rose from 2.64 million on 1 January 2025 to 2.81 million a year later. In 2015, 2021, 2022 and 2023 they lost more than they added.
- **Early 2026 was a setback.** They lost 455,000 colonies from January to March, the most in a quarter since early 2021, and on 1 April had 1% fewer than a year earlier (2.84 million against 2.88 million).
- **Heavy losses in every season.** January-March losses ran 12-18% of colonies over 2015-2026, and October-December losses were as large or larger in about half the years.
- **Varroa mites are the main stressor**, affecting 22-28% of colonies in each quarter of 2025-26, more than pesticides, diseases or other pests.

## Data

### data/colonies-by-quarter.csv

One row per state (plus "Other States" and the United States) and quarter, 2015-Q1 to 2026-Q2 (1,952 rows), for operations with five or more colonies: colonies at the start of the quarter, the maximum during it, colonies lost, percent lost, colonies added, colonies renovated (requeened or given new bees) and percent renovated.

### data/stressors-by-quarter.csv

The same states and quarters: percent of colonies affected at any time in the quarter by varroa mites, other pests and parasites, diseases, pesticides, other causes and unknown causes (a colony can be affected by more than one).

Each annual release repeats the previous year's quarters; where they overlap, the latest release is used for the whole quarter and its date is in `release`. NASS symbols ("-" zero, "(Z)" less than half the unit, "(X)" not applicable, "(D)" withheld, "(NA)" not available) become empty cells with the meaning in `flags`. Values are otherwise copied unchanged.

## Caveats

- **2019 April-June has rows but no values**: NASS suspended data collection for that quarter.
- **The latest quarters are first estimates.** NASS often revises them, sometimes substantially, in the next release (US losses for January-March 2021 rose from 373,000 to 465,000).
- **Operations with five or more colonies only.** NASS also surveys smaller operations once a year; those tables are not included here.
- **States vary.** NASS publishes the main beekeeping states separately and groups the rest as "Other States"; from July 2024 (in releases from 2025 on) only about 20 states are shown separately. Colonies move between states during the year, so state figures include migratory colonies.

## Source and licence

Source: USDA National Agricultural Statistics Service, Honey Bee Colonies, annual releases from May 2016 to August 2026, via ESMIS (https://esmis.nal.usda.gov/publication/honey-bee-colonies), retrieved 19 December 2026. `archive/releases/` holds the 11 release zips as downloaded and `archive/sources.json` their URLs, sizes and sha256.

Licence: public domain. The data are a work of the US federal government and are not subject to copyright in the United States. Please credit USDA NASS, Honey Bee Colonies.

## Upkeep

Frozen snapshot. NASS publishes a new release each August; to update, run `python3 scripts/fetch.py` and `python3 scripts/build.py` and update the figures quoted here.
