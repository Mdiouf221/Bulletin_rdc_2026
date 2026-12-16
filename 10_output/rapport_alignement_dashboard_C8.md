# Contrôle du tableau de bord distribué — C.8, 19 novembre 2026

Le calcul exécuté par `dashboard_regimes.html` concorde avec l’intégration Python pour les deux années contrôlées. Il ajoute au numérateur de C.2 les bénéficiaires des prestations retenues pour C.8 selon les décisions de l’année. Les repas scolaires du PAM restent exclus de C.2. La somme ne déduplique pas les enfants qui auraient reçu les deux prestations.

| Année | C.2 hors PAM | Repas scolaires du PAM | Numérateur C.8 | Dénominateur C.8 | Taux C.8 |
|---|---:|---:|---:|---:|---:|
| 2024 | 914 223 | 272 000 | 1 186 223 | 106 686 336 | 1,1 % |
| 2025 | 448 | 145 030 | 145 478 | N/D | N/D |

En 2024, le calcul conserve l’estimation de C.2 avant arrondi (914 222,57). Le dénominateur est de 109 276 265 personnes moins 2 529 801 cotisants actifs (C.9) et 60 128 pensionnés de vieillesse (C.7). En 2025, ces deux effectifs sont absents : la population totale ne peut pas servir de dénominateur par défaut. Le numérateur reste disponible.

**Sources et comparabilité.** Les calculs reprennent les données et décisions du bulletin, sans nouvelle collecte. L’annexe C documente les prestations familiales (ESS CNSS et CNSSAP, sources primaires ; composante CNSS estimée). Pour le PAM, le chiffre de 2024 provient du récit du rapport annuel officiel ; celui de 2025 compte les élèves servis sur site (ESS PAM, source primaire). La différence n’est pas une évolution à périmètre constant.

**Vérification.** Recalcul en lecture seule avec `integrer_dashboard_bulletin.py`, puis exécution du JavaScript du HTML livré avec `dashboard_settings.json` et `questionnaire_data.json`. Les trois tests JavaScript échouaient sur l’ancien HTML et réussissent sur le nouveau ; ils couvrent les chiffres, la ventilation PAM, son exclusion de C.2 et la distinction entre zéro observé et donnée absente. Les neuf tests de l’intégration Python réussissent également.

```powershell
node --test 09_scripts\test_dashboard_c8.cjs
py -B -m unittest discover -s 09_scripts -p test_integrer_dashboard_bulletin.py
```

Le générateur et le HTML livré ont été actualisés. Aucune intervention sur les paramètres, le chapitre 4 ou l’export Word.

**Ligne proposée au journal des modifications :** 2026-11-19 — Tableau de bord C.8 aligné sur l’intégration Python : inclusion des repas scolaires du PAM et absence de taux si un effectif à retrancher manque ; contrôle 2024–2025, C.2 inchangé.
