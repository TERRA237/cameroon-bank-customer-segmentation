"""Export marketing campaign lists, one CSV per customer segment.

Each list carries a ready-to-send SMS message in English and French,
so the CRM or bulk-SMS platform can import it directly.

Usage:
    python automation/campaign_lists.py
"""
import pathlib

import pandas as pd

ROOT = pathlib.Path(__file__).resolve().parents[1]

MESSAGES = {
    "Dormant / at risk": ("We miss you! Use your account this month and enjoy zero transfer fees.",
                          "Vous nous manquez ! Utilisez votre compte ce mois-ci : transferts sans frais."),
    "Active traders": ("Grow your business: working-capital loans approved in 48 hours.",
                       "Developpez votre commerce : credit de tresorerie en 48 heures."),
    "Salaried everyday": ("Need cash before payday? Try our salary advance in the mobile app.",
                          "Besoin d'argent avant la paie ? Essayez l'avance sur salaire dans l'application."),
    "Remittance receivers": ("Turn family transfers into savings: open a goal savings account today.",
                             "Transformez vos transferts en epargne : ouvrez un compte epargne objectif."),
    "Business & SME": ("Your relationship manager will contact you about payroll and POS services.",
                       "Votre conseiller vous contactera pour les services de paie et TPE."),
}


def build_lists(segments: pd.DataFrame, out_dir: pathlib.Path) -> dict:
    out_dir.mkdir(parents=True, exist_ok=True)
    counts = {}
    for seg, g in segments.groupby("segment"):
        en, fr = MESSAGES.get(seg, ("", ""))
        g = g.assign(sms_en=en, sms_fr=fr).sort_values("monetary_xaf", ascending=False)
        fname = seg.lower().replace(" / ", "_").replace(" & ", "_").replace(" ", "_") + ".csv"
        g[["customer_id", "city", "segment", "sms_en", "sms_fr"]].to_csv(out_dir / fname, index=False)
        counts[seg] = len(g)
    return counts


if __name__ == "__main__":
    segs = pd.read_csv(ROOT / "data" / "customer_segments.csv")
    counts = build_lists(segs, ROOT / "output" / "campaigns")
    for seg, n in counts.items():
        print(f"{seg:<22} {n:>5} customers")
    assert sum(counts.values()) == len(segs)
