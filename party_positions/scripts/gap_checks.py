"""Why do experts place FN/RN further right than its issue scores imply? Two checks (NOTES.md, findings 8 and 9).

Check 1 (salience): does weighting issues by their salience to each party close the FN/RN gap?

Finding 7: with equal economic/cultural weights fitted on the other parties, experts place FN/RN 1.5-2.4 points
further right than its issue scores imply. Here each party's economic and cultural means are weighted by how
important experts say each bundle is to that party (CHES salience items, 0-10), and the same check is rerun.

Salience of a bundle, by availability:
  - "bundle" version: lrecon_salience / galtan_salience where present (2014-2024); otherwise the mean of the
    item saliences of the bundle (2006, 2010).
  - "items" version: the mean of the item saliences that exist for the 8 items in that wave; falls back to
    lrecon/galtan_salience where no item salience exists (2014).
Only the ratio of the two saliences matters: mean_sal = (s_econ * econ + s_cult * cult) / (s_econ + s_cult).

Check 2 (items outside the block): add nationalism (2006, 2014-2024; missing 2010) and anti-Islam rhetoric
(2019-2024; a salience item: how much the party uses it, kept out of the main means for that reason) to the cultural
mean, and rerun the same check. Each variant is compared with the baseline fitted on the same waves.

Run:  python3 -I scripts/gap_checks.py   (reads data_raw/, writes tables/gap_checks.csv, prints a summary)
"""
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data_raw" / "1999-2024_CHES_dataset_meansV2.csv"
TAB = ROOT / "tables"
TAB.mkdir(exist_ok=True)

FRANCE, WAVES = 6, [2006, 2010, 2014, 2019, 2024]
ECON = {"spendvtax": "spendvtax_salience", "deregulation": "dereg_salience", "redistribution": "redist_salience"}
CULT = {"civlib_laworder": "civlib_salience", "religious_principles": "relig_salience",
        "immigrate_policy": "immigrate_salience", "multiculturalism": "multicult_salience",
        "ethnic_minorities": "ethnic_salience"}
FN = ["FN", "RN"]


def load() -> pd.DataFrame:
    d = pd.read_csv(RAW)
    fr = d[(d.country == FRANCE) & d.year.isin(WAVES)].copy()
    fr["econ"] = fr[list(ECON)].mean(axis=1, skipna=False)
    fr["cult"] = fr[list(CULT)].mean(axis=1, skipna=False)
    fr["balanced"] = (fr.econ + fr.cult) / 2
    fr["cult_nat"] = fr[list(CULT) + ["nationalism"]].mean(axis=1, skipna=False)
    fr["cult_nat_islam"] = fr[list(CULT) + ["nationalism", "anti_islam_rhetoric"]].mean(axis=1, skipna=False)
    fr["balanced_nat"] = (fr.econ + fr.cult_nat) / 2
    fr["balanced_nat_islam"] = (fr.econ + fr.cult_nat_islam) / 2
    item_e = fr[list(ECON.values())].mean(axis=1)  # skips missing item saliences
    item_c = fr[list(CULT.values())].mean(axis=1)
    # bundle version: prefer the bundle salience items, fall back to item saliences
    fr["s_econ_bundle"] = fr.lrecon_salience.fillna(item_e)
    fr["s_cult_bundle"] = fr.galtan_salience.fillna(item_c)
    # items version: prefer item saliences, fall back to the bundle items
    fr["s_econ_items"] = item_e.fillna(fr.lrecon_salience)
    fr["s_cult_items"] = item_c.fillna(fr.galtan_salience)
    for v in ("bundle", "items"):
        se, sc = fr[f"s_econ_{v}"], fr[f"s_cult_{v}"]
        fr[f"sal_{v}"] = (se * fr.econ + sc * fr.cult) / (se + sc)
    return fr


def residuals(fr: pd.DataFrame, col: str, rows=None) -> pd.Series:
    """lrgen minus its linear prediction from `col`, the line fitted on every party except FN/RN (within `rows`)."""
    ok = fr[col].notna() & fr.lrgen.notna()
    if rows is not None:
        ok &= rows
    fit = ok & ~fr.party.isin(FN)
    b, a = np.polyfit(fr.loc[fit, col], fr.loc[fit, "lrgen"], 1)
    return (fr.lrgen - (a + b * fr[col])).where(ok)


def main() -> None:
    fr = load()
    cols = ["balanced", "sal_bundle", "sal_items"]
    for c in cols:
        fr[f"res_{c}"] = residuals(fr, c)
    keep = ["year", "party", "lrgen", "econ", "cult", "s_econ_bundle", "s_cult_bundle", "s_econ_items",
            "s_cult_items"] + cols + [f"res_{c}" for c in cols]
    fn = fr.party.isin(FN)
    print("CHECK 1. Gap = lrgen minus the line fitted without FN/RN (points).")
    for c in cols:
        r = fr[f"res_{c}"]
        print(f"{c:11s} FN/RN by wave: {r[fn].round(2).tolist()}  | REC 2024: {r[fr.party == 'REC'].round(2).tolist()}"
              f"  | other parties: max |gap| {r[~fn].abs().max():.2f}, sd {r[~fn].std():.2f}"
              f"  | r(lrgen) {fr[[c, 'lrgen']].corr().iloc[0, 1]:.3f}")
    print("\nFN/RN salience shares of culture, s_cult / (s_econ + s_cult):")
    for v in ("bundle", "items"):
        share = fr[f"s_cult_{v}"] / (fr[f"s_econ_{v}"] + fr[f"s_cult_{v}"])
        print(f"  {v:6s} FN/RN {share[fn].round(2).tolist()}  | other parties' median {share[~fn].median():.2f}")

    print("\nCHECK 2. Items outside the block; each variant against the baseline on the same waves.")
    for col, label in (("balanced_nat", "+ nationalism"), ("balanced_nat_islam", "+ nationalism + anti-Islam")):
        rows = fr[col].notna()
        base, new = residuals(fr, "balanced", rows), residuals(fr, col, rows)
        fr[f"res_{col}"] = new
        keep += [col, f"res_{col}"]
        sel = fn & rows
        print(f"{label}  waves {sorted(fr.loc[rows, 'year'].unique().tolist())}")
        print(f"  FN/RN gap, baseline: {base[sel].round(2).tolist()}  -> with items: {new[sel].round(2).tolist()}")
        rec = fr.party == "REC"
        print(f"  REC 2024: {base[rec].round(2).tolist()} -> {new[rec].round(2).tolist()}"
              f"  | other parties sd {base[~fn & rows].std():.2f} -> {new[~fn & rows].std():.2f}")
        print(f"  FN/RN cultural mean: {fr.loc[sel, 'cult'].round(2).tolist()} -> {fr.loc[sel, col.replace('balanced', 'cult')].round(2).tolist()}")
    fr[keep].round(2).sort_values(["year", "lrgen"]).to_csv(TAB / "gap_checks.csv", index=False)


if __name__ == "__main__":
    main()
