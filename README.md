# strategic-voting-survey-2RS

Survey side of the strategic-voting project on French two-round presidential elections: how respondents and
experts perceive candidates' and parties' positions. Companion to
[strategic-voting-abm-2RS](https://github.com/clarasalas/strategic-voting-abm-2RS).

| Folder | What | Status |
|---|---|---|
| `party_positions/` | Where parties and candidates sit: experts (Chapel Hill Expert Survey, French parties 2006–2024: issue positions, constructed left–right means, experts' general left–right) and, later, respondents' left–right placements of candidates | CHES part started |
| `electorate_positions/` | Where respondents place themselves on left–right | empty, waits for the CDSP data |
| `vote_intentions/` | First-round vote intention and how firm it is | empty, waits for the CDSP data |
| `acceptable_sets/` | Which candidates a respondent could or would never vote for: second choice, "never vote for", "could vote for", propensity to vote | empty, waits for the CDSP data |
| `viability_beliefs/` | Who respondents expect to reach the second round | empty, waits for the CDSP data |
| `vote_outcomes/` | Recalled first-round vote, decision timing, stated motive | empty, waits for the CDSP data |

**Data are not included.** CHES files are fetched by `party_positions/scripts/download.sh` (cite CHES as its
codebook asks). The French electoral panels (CDSP, Sciences Po) are restricted access and are never committed.
