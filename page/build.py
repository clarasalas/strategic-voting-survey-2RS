"""Build the interactive page, docs/index.html, from the CHES trend file.

    python3 -I page/build.py

The template, page/template.html, holds the text, the style and the charts; this script only fills in the data,
so the page is one standalone file. Every number comes from party_positions/data_raw/ (fetched by
party_positions/scripts/download.sh), through the same computations as party_positions/scripts/gap_checks.py.
The page shows French parties' values only; the CHES file itself is not redistributed.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "party_positions" / "scripts"))
import gap_checks as gc  # noqa: E402

TEMPLATE = Path(__file__).with_name("template.html")
OUT = ROOT / "docs" / "index.html"

ITEMS = {  # key: (label, what a high score means)
    "spendvtax": ("Taxes and services", "tax cuts over public services"),
    "deregulation": ("Market regulation", "deregulation"),
    "redistribution": ("Redistribution", "against redistribution"),
    "econ_interven": ("State intervention", "against state intervention"),
    "civlib_laworder": ("Civil liberties", "law and order over civil liberties"),
    "religious_principles": ("Religion in politics", "religious principles in politics"),
    "immigrate_policy": ("Immigration", "restrictive immigration policy"),
    "multiculturalism": ("Multiculturalism", "assimilation over multiculturalism"),
    "ethnic_minorities": ("Ethnic minorities", "against minority rights"),
    "nationalism": ("Nationalism", "nationalist over cosmopolitan"),
    "sociallifestyle": ("Social lifestyle", "against liberal lifestyles"),
    "womens_rights": ("Women's rights", "against women's rights policies"),
    "lgbtq_rights": ("LGBTQ rights", "against LGBTQ rights"),
    "samesex_marriage": ("Same-sex marriage", "against same-sex marriage"),
    "environment": ("Environment", "growth over environment"),
    "climate_change": ("Climate", "growth over climate action"),
    "urban_rural": ("Urban and rural", "rural interests"),
    "regions": ("Decentralisation", "against decentralisation"),
    "eu_position_10": ("European Union", "for European integration"),
    "protectionism": ("Trade", "protectionism"),
    "people_vs_elite": ("People and elites", "the people, not elites, should decide"),
}
MATTERS = {
    "economic": ["spendvtax", "deregulation", "redistribution", "econ_interven"],
    "cultural": ["civlib_laworder", "religious_principles", "immigrate_policy", "multiculturalism",
                 "ethnic_minorities", "nationalism", "sociallifestyle", "womens_rights", "lgbtq_rights",
                 "samesex_marriage"],
    "other": ["environment", "climate_change", "urban_rural", "regions", "eu_position_10", "protectionism",
              "people_vs_elite"],
}
NAMES = {
    "FN": "Front national", "RN": "Rassemblement national", "REC": "Reconquête", "MPF": "Mouvement pour la France",
    "DLF": "Debout la France", "UMP": "Union pour un mouvement populaire", "LR": "Les Républicains",
    "NC": "Nouveau Centre", "AC": "Alliance centriste", "PRV": "Parti radical (valoisien)",
    "UDF": "Union pour la démocratie française", "MODEM": "Mouvement démocrate", "MoDem": "Mouvement démocrate",
    "LREM": "La République en marche", "RE": "Renaissance", "Horizons": "Horizons",
    "PRG": "Parti radical de gauche", "PS": "Parti socialiste", "VERTS": "Les Verts",
    "EELV": "Europe Écologie Les Verts", "LE/EELV": "Les Écologistes (EELV)", "PCF": "Parti communiste français",
    "PG": "Parti de gauche", "Ensemble": "Ensemble!", "FI": "La France insoumise",
}


def _r(x, n=2):
    return None if x is None or pd.isna(x) else round(float(x), n)


def build() -> Path:
    fr = gc.load()
    fr["eu_position_10"] = (fr["eu_position"] - 1) * 10 / 6
    fr["mean_general"] = fr[list(gc.ECON) + list(gc.CULT)].mean(axis=1, skipna=False)
    fn = fr.party.isin(gc.FN)

    # the line experts' general left-right ~ balanced mean, fitted without FN/RN (finding 7)
    fit = ~fn & fr.balanced.notna()
    slope, intercept = np.polyfit(fr.loc[fit, "balanced"], fr.loc[fit, "lrgen"], 1)
    fr["gap"] = fr.lrgen - (intercept + slope * fr.balanced)

    parties = {}
    for y, g in fr.groupby("year"):
        parties[int(y)] = [dict(
            p=r.party, name=NAMES.get(r.party, r.party), vote=_r(r.vote, 1), lrgen=_r(r.lrgen), lrecon=_r(r.lrecon),
            galtan=_r(r.galtan), econ=_r(r.econ), cult=_r(r.cult), balanced=_r(r.balanced),
            general=_r(r.mean_general), gap=_r(r.gap),
            items={k: _r(getattr(r, k)) for k in ITEMS if pd.notna(getattr(r, k))},
        ) for r in g.sort_values("lrgen").itertuples()]

    corr = {int(y): _r(g[["econ", "cult"]].corr().iloc[0, 1]) for y, g in fr.groupby("year")}

    # the checks of findings 7-9: FN/RN gap under each way of combining the issues
    checks = []
    for col, label, short, note in (("balanced", "Economy and culture weighted equally", "Equal weights", "the baseline"),
                             ("sal_bundle", "Weighted by importance to the party", "By importance", "experts' salience ratings"),
                             ("sal_items", "Weighted by importance, item by item", "By importance, items", "where item ratings exist"),
                             ("balanced_nat", "Adding nationalism", "+ nationalism", "2006, 2014–2024"),
                             ("balanced_nat_islam", "Adding nationalism and anti-Islam rhetoric", "+ anti-Islam too", "2019–2024")):
        res = gc.residuals(fr, col, fr[col].notna())
        base = gc.residuals(fr, "balanced", fr[col].notna())   # the baseline on the same waves
        other = res[~fn].abs().max()
        checks.append(dict(label=label, short=short, note=note, other_max=_r(other),
                           closed_max=_r((base - res)[fn].max()),
                           fn={int(y): _r(v) for y, v in zip(fr.loc[fn, "year"], res[fn]) if pd.notna(v)}))
    rn = fr[fn].sort_values("year")
    rn_econ = [dict(year=int(r.year), p=r.party, items=_r(r.econ), lrecon=_r(r.lrecon)) for r in rn.itertuples()]

    data = dict(waves=sorted(parties), parties=parties, corr=corr, fit=dict(a=_r(intercept, 3), b=_r(slope, 3)),
                items={k: dict(label=v[0], high=v[1]) for k, v in ITEMS.items()}, matters=MATTERS,
                checks=checks, rn_econ=rn_econ, n=int(fr.balanced.notna().sum()))
    html = TEMPLATE.read_text().replace("/*__DATA__*/null", json.dumps(data, ensure_ascii=False, separators=(",", ":")))
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(html)
    return OUT


if __name__ == "__main__":
    path = build()
    print(f"wrote {path.relative_to(ROOT)} ({path.stat().st_size / 1e3:.0f} kB)")
