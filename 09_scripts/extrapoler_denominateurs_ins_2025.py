"""Reproduire les dénominateurs 2025 à partir des constructions 2019–2024 du bulletin."""
import json
from pathlib import Path

import xlsxwriter


ROOT = Path(__file__).resolve().parents[1]
SETTINGS = ROOT / "10_output" / "dashboard_settings.json"
OUTPUT = ROOT / "06_donnees" / "INS" / "Denominateurs_INS_extrapolation_2025.xlsx"
SERIES = [
    ("global_131", "total", "C.1 — Population totale", "Canevas INS, A1"),
    ("ind_22_enfants", "child", "C.2 — Enfants de 0 à 17 ans", "Canevas INS : part des 0–17 ans (A3) × population totale"),
    ("ind_23_maternite", "mat", "C.3 — Naissances estimées", "Source mixte : population INS × taux de natalité DonnéesMondiales.com / 1 000"),
    ("ind_24_handicap", "handicap", "C.4 — Handicap grave", "Hypothèse BIT/OMS : 3 % de la population totale (C.1)"),
    ("ind_25_atmp", "lf", "C.5 — Population active estimée", "Canevas INS : part des actifs (A6) × population totale"),
    ("ind_27_vieillesse", "ret", "C.7 — Population de 60 ans et plus", "Canevas INS : part des 60 ans et plus (A5) × population totale"),
    ("ind_29_cotisants", "active", "C.9 — Population de 15 à 64 ans (approx.)", "Canevas INS : population active estimée moins les 65 ans et plus"),
]


def main():
    settings = json.loads(SETTINGS.read_text(encoding="utf-8"))
    denom = settings["denomSettings"]
    constructions = denom["denominatorConstructions"]
    years = list(range(2019, 2025))
    with xlsxwriter.Workbook(OUTPUT) as book:
        sheet = book.add_worksheet("Dénominateurs")
        header = book.add_format({"bold": True, "bg_color": "#215477", "font_color": "white"})
        number = book.add_format({"num_format": "#,##0"})
        estimate = book.add_format({"num_format": "#,##0", "bold": True, "bg_color": "#FFF2CC"})
        sheet.merge_range("A1:I1", "Dénominateurs ODD 1.3.1 — estimations du bulletin, non transmises par l’INS", header)
        sheet.merge_range("A2:I2", "2025 : prolongement sur un an au taux de croissance annuel moyen de 2019 à 2024 (cinq intervalles), sauf C.4 = 3 % de C.1.")
        sheet.write_row("A4", ["Indicateur (personnes)", *years, "Extrapolation 2025", "Sources et construction des séries historiques"], header)
        sheet.freeze_panes(4, 1)
        sheet.set_column("A:A", 49)
        sheet.set_column("B:G", 15)
        sheet.set_column("H:H", 24)
        sheet.set_column("I:I", 94)
        for index, (key, short, label, provenance) in enumerate(SERIES, 5):
            values = [constructions[f"{key}::{year}"]["value"] for year in years]
            method = "extrapolation_tcam_ins"
            meta = "Estimation du bulletin : extrapolation de la série 2019–2024. " + provenance
            formula = f"=ROUND(G{index}*(G{index}/B{index})^(1/5),0)"
            value = round(values[-1] * (values[-1] / values[0]) ** (1 / 5))
            if short == "handicap":
                value = round(constructions["global_131::2025"]["value"] * 0.03)
                formula, method = "=ROUND(H5*3%,0)", "handicap_population_extrapolee"
                meta = "Estimation du bulletin : 3 % de la population totale extrapolée à partir de la série INS 2019–2024."
            sheet.write(f"A{index}", label)
            sheet.write_row(f"B{index}", values, number)
            sheet.write_formula(f"H{index}", formula, estimate, value)
            sheet.write(f"I{index}", provenance)
            denom["manual_data"][short]["2025"] = {"value": value, "comment": meta}
            constructions[f"{key}::2025"] = dict(
                indicatorKey=key, year=2025, sourceKey="manual", params={"method": method},
                value=value, status="draft", meta=meta, sourceYears=years,
                warnings=["Estimation du bulletin, non transmise par l’INS."],
            )
        sheet.merge_range("A13:I13", "C.6 : non applicable. C.8 : dénominateur dérivé non calculable en 2025, faute d’effectifs de pensionnés et de cotisants.")
    SETTINGS.write_text(json.dumps(settings, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
