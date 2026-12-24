<h1 align="center">What “left–right” is made of</h1>

<p align="center">
How French parties sit on many issues and on one left–right line, as experts see them (2006–2024), and, once the
panel survey data arrive, as voters see them.
</p>

<p align="center">
  <a href="https://clarasalas.github.io/strategic-voting-survey-2RS/">
    <img src="https://img.shields.io/badge/Open%20the%20interactive%20page-1a1a1a?style=for-the-badge" alt="Open the interactive page">
  </a>
</p>

<p align="center">
  <a href="https://clarasalas.github.io/strategic-voting-survey-2RS/">
    <img src="docs/preview.png" width="760" alt="The interactive page: three left–right positions per French party in 2024, from the issue means to the experts' placement">
  </a>
</p>

<p align="center">
Click the image to explore every wave: where each party stands issue by issue, how experts' single left–right
placement compares with its issues, and what the left–right line leaves out.
</p>

## About

In a two-round election, only the top two candidates of the first round reach the runoff. Voters whose favourite
looks out of reach may switch to a candidate who can make it: this is strategic voting. This project is one of four
that study how it works, with an agent-based model,
[strategic-voting-thesis-model-2RS](https://github.com/clarasalas/strategic-voting-thesis-model-2RS), a geographic study,
[strategic-voting-geo-2RS](https://github.com/clarasalas/strategic-voting-geo-2RS), and a study of the polls,
[strategic-voting-polls-2RS](https://github.com/clarasalas/strategic-voting-polls-2RS).

The model places voters and candidates on a single left–right line. This project looks at that line from the survey
side: what it is made of, and how voters use it. It starts with the experts, using the Chapel Hill Expert Survey
(CHES), which places French parties both issue by issue and on a general left–right scale. The French electoral
panels (CDSP, Sciences Po), which will add voters' own placements, intentions and expectations, are requested.

## Main findings

**On economic and cultural issues, French parties line up in the same order.** A party further left on the economy
is further left on culture too: the correlation between parties' economic and cultural positions is between 0.76 and
0.89 in every wave. One left–right line loses little for most parties.

<details>
<summary>Supporting evidence: the correlation by wave</summary>

<br>

Economic positions: the mean of three issues (taxes and services, regulation, redistribution). Cultural positions:
the mean of five (civil liberties, religion, immigration, multiculturalism, minorities). 0 = left, 10 = right.

| | 2006 | 2010 | 2014 | 2019 | 2024 |
|---|---|---|---|---|---|
| Parties | 8 | 9 | 13 | 9 | 10 |
| Correlation, economic and cultural positions | 0.89 | 0.82 | 0.80 | 0.76 | 0.81 |

</details>

**Experts' left–right follows the issues, except for one party.** For every party but the FN/RN, experts' general
placement is close to an equal mix of its economic and cultural positions, never more than 1.1 points away. The FN/RN
is placed 1.5 to 2.4 points further right than its issues imply, in every wave, and the gap widened after 2014, when
its economic positions moved towards the centre. Reconquête, in 2024, is placed where its issues imply (+0.8).

<details>
<summary>Supporting evidence: the gap by wave</summary>

<br>

Experts' general left–right against the balanced issue mean (economic and cultural means averaged), with a line
fitted on the 44 party-waves without the FN/RN: slope 1.12, so experts spread parties slightly further apart than
the issue means do. Points above that line:

| | 2006 | 2010 | 2014 | 2019 | 2024 |
|---|---|---|---|---|---|
| FN/RN | +1.5 | +1.5 | +2.4 | +2.3 | +2.0 |
| FN/RN economic positions (issue mean) | 6.5 | 6.3 | 4.7 | 4.6 | 4.3 |
| FN/RN cultural positions (issue mean) | 9.0 | 8.9 | 8.5 | 8.9 | 8.1 |

</details>

**Neither salience nor missing issues explain the gap.** Weighting issues by how important they are to each party, or
adding nationalism and anti-Islam rhetoric, closes half a point at most; 1 to 2 points remain. The gap is economic:
the same experts put the FN/RN at 6 to 7 on their general economic scale, but at 4.3 to 4.7 on the three economic
issues since 2014. What remains is the party's reputation, or an economic right-wingness the issues miss, such as
welfare reserved for nationals, which CHES does not ask about.

<details>
<summary>Supporting evidence: the checks</summary>

<br>

FN/RN points above the line, each line refitted without the FN/RN on the waves where its items exist:

| | 2006 | 2010 | 2014 | 2019 | 2024 |
|---|---|---|---|---|---|
| Economic and cultural positions weighted equally | 1.49 | 1.52 | 2.41 | 2.33 | 2.03 |
| Weighted by their importance to the party (experts' salience ratings) | 1.26 | 1.07 | 2.18 | 2.02 | 2.07 |
| The same, item by item where ratings exist | 1.24 | 1.05 | 2.16 | 1.80 | 1.56 |
| Adding nationalism | 1.47 | – | 2.43 | 2.32 | 1.90 |
| Adding nationalism and anti-Islam rhetoric | – | – | – | 2.04 | 1.53 |

The FN/RN's cultural positions are already at 8 to 9 out of 10, so no cultural item can lift them much. Code:
[`party_positions/scripts/gap_checks.py`](party_positions/scripts/gap_checks.py).

</details>

**The line leaves out a second dimension.** On the EU, trade and "the people against elites", the far left and the
far right sit together and the centre stands apart. These issues are unrelated to left–right but closely related to
each other: across the 19 party-waves where all three were asked (2019 and 2024), support for the EU correlates −0.92
with protectionism and −0.73 with the people-against-elites view. This is where La France insoumise and the RN, far
apart on the line, are close.

More in the [interactive page](https://clarasalas.github.io/strategic-voting-survey-2RS/): every party issue by issue,
wave by wave.

## Coming next

The rest of the repository waits for the French electoral panels (ENEF 2017 and 2022, PEF 2002 and 2007):

| Folder | What it will hold |
|---|---|
| [`party_positions/`](party_positions/) | voters' left–right placements of the candidates, against the experts' (the CHES part is done) |
| `electorate_positions/` | where respondents place themselves on left–right |
| `vote_intentions/` | first-round vote intention, and how firm it is |
| `acceptable_sets/` | second choice, candidates a respondent would never vote for, those they could |
| `viability_beliefs/` | which candidates respondents expect to reach the second round |
| `vote_outcomes/` | recalled first-round vote, when it was decided, and why |

The first question for the panels follows from the findings above: do voters also place the RN at 8 to 9, whatever
its economic programme, or nearer its issue positions?

## Reproduce

```bash
bash party_positions/scripts/download.sh          # fetches the CHES trend file and codebook into data_raw/
python3 -I party_positions/scripts/gap_checks.py  # the checks behind the findings, written to tables/
python3 -I page/build.py                          # rebuilds the interactive page, docs/index.html
```

Python 3 with pandas and numpy. The interactive page is a single standalone file, published with GitHub Pages from
the `docs/` folder (see [`docs/README.md`](docs/README.md)).

<details>
<summary><strong>Repository layout</strong></summary>

<br>

```
party_positions/
  scripts/       download of the CHES file, and the checks of the findings
  item_coding.csv  every CHES issue: bundle, direction, waves, whether it enters the means
electorate_positions/, vote_intentions/, acceptable_sets/, viability_beliefs/, vote_outcomes/
                 empty until the panel data arrive
page/            the interactive page: build script and template (text, style, charts)
docs/            the interactive page (generated) and its preview
```

</details>

<details>
<summary><strong>The data and its sources</strong></summary>

<br>

* **Chapel Hill Expert Survey, trend file 1999–2024** (means per party and wave), fetched by
  `party_positions/scripts/download.sh` from the CHES release on GitHub. Cite as: Rovny, Bakker, Hooghe, Jolly,
  Marks, Polk, Steenbergen and Vachudova (2025), “The 2024 Chapel Hill Expert Survey on political party positioning
  in Europe: Twenty-five years of party positional data”, *Electoral Studies* 97,
  [doi:10.1016/j.electstud.2025.102981](https://doi.org/10.1016/j.electstud.2025.102981). The file is not
  redistributed here; the page shows the values of French parties only.
* **French electoral panels** (CDSP, Sciences Po): restricted access, requested. Never committed: only results
  will be.

</details>

<details>
<summary><strong>Methodological choices</strong></summary>

<br>

* **France only**, and only the parties CHES covers: nothing is imputed.
* **The issue means** use the eight issues asked in every wave since 2006: three economic (taxes and services,
  regulation, redistribution) and five cultural (civil liberties, religion in politics, immigration,
  multiculturalism, ethnic minorities). The *balanced* mean averages the economic and the cultural means, so the two
  count equally; the plain mean of the eight is shown as a check.
* **Issues with no left–right direction in France** (the EU, protectionism, people against elites, urban and rural,
  decentralisation, the environment) are shown but never averaged. The EU position, 1 to 7 in CHES, is rescaled to
  0–10.
* **Anti-Islam rhetoric** measures how much a party uses it, not a position: it is used only as a check.
* **The line** relating experts' left–right to the issue mean is fitted without the FN/RN, so that the party being
  examined does not shape the comparison.

Every issue's coding is in [`party_positions/item_coding.csv`](party_positions/item_coding.csv).

</details>

## Licence

Copyright © 2026 Clara Salas.

The code is free software, licensed under the [GNU General Public License v3.0 or later](LICENSE): you may use,
modify and redistribute it, and anything you distribute that is based on it must be released under the same
licence. The issue coding and the interactive page's text, charts and preview are licensed under
[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/); the CHES values keep the terms of their source. See
[`LICENSE-DATA.md`](LICENSE-DATA.md).

---

Clara Salas (ENS-PSL). Complementary analysis to the agent-based model
[strategic-voting-thesis-model-2RS](https://github.com/clarasalas/strategic-voting-thesis-model-2RS), which started as a master's
thesis.
