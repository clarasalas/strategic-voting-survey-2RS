# Supply curiosity: what experts' and people's left–right are made of

*Started 5 Dec 2026. A curiosity project, not a paper: to understand the context of the main model's one left–right
axis. Background: two literature and data checks kept in the author's local notes (`SUPPLY_GAPS_REPORT.md`, `SUPPLY_LR_REPORT.md`), not in this repository.*

## Question

Parties have positions on many issue dimensions. A "general left–right" squashes them onto one line. Compare, for
French parties, three left–right positions:

1. **Mean of the issue scores**: a constructed baseline, equal weights (mean within each bundle, then across
   bundles; the plain mean of all items as a check).
2. **Experts' general left–right**: CHES `lrgen`.
3. **People's left–right**: respondents' mean placement of candidates (ENEF 2017 w13 `MQ6BIS_*`, ENEF 2022 w9
   `XX9POLPERSO_*`). Waits for the CDSP data.

Then: which issues each one follows (correlations, then regressions on 2–3 PCA components).

## Choices (conventions unless stated)

- **France only.** Other countries are not compared.
- **Only parties CHES covers.** No imputation. Candidates without a CHES party (Arthaud, Poutou, Lassalle, Asselineau,
  Cheminade) appear only on the people's side, marked. Timing gaps use the nearest wave, labelled (2022:
  Dupont-Aignan from 2019, Zemmour from 2024).
- **Item directions and bundles:** `item_coding.csv`. Items with no left–right direction in France (EU,
  protectionism, people vs elite, urban–rural, regions) are shown but not averaged. `anti_islam_rhetoric` is a
  salience item and is excluded from positions.
- **Waves:** issue items exist from 2006. A consistent set over 2006–2024: 3 economic items + 5 cultural items
  (`civlib_laworder`, `religious_principles`, `immigrate_policy`, `multiculturalism`, `ethnic_minorities`), 49
  French party-waves. 1999 and 2002 have the summary scales only.

## Data

`scripts/download.sh` fetches the CHES trend file (1999–2024, means) and codebook into `data_raw/`. **Do not
redistribute `data_raw/`**: no licence was found (citation requested: Rovny et al. 2025 and the trend-file
citation in the codebook).

Codebook discrepancies found (5 Dec): `people_vs_elite` is documented as "asked since 2024" but has 2019 values;
`protectionism` as "only asked in 2019" but has 2024 values.

## Status

- [x] Download; item coding checked with the user (5 Dec: environment shown, not averaged; anti-Islam rhetoric out; balanced and general means)
- [x] Figures: one dot figure per matter (economic, cultural, not clearly left–right, left–right summaries) × wave, plus `three_positions.png` (one line per party: the two means → experts' L–R); other formats tried and dropped 5 Dec. Figures, their script and `NOTES.md` are kept locally for now, not published
- [x] Gap checks (`scripts/gap_checks.py`): do salience weights, or nationalism and anti-Islam rhetoric, close the FN/RN gap? A few tenths each; 1–2 points remain
- [ ] PCA on the consistent item block; experts' regression on the components
- [ ] People's side (CDSP data)
