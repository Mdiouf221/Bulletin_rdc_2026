# ESS — Enquêtes sur les Sources Statistiques

Ce dossier regroupe les fichiers ESS (tableaux statistiques standardisés) issus du dernier Bulletin statistique de la protection sociale en RDC.

## Structure

| Sous-dossier | Contenu |
|---|---|
| `ESS_RDC_tous_regimes/` | Fichiers ESS consolidés tous régimes confondus |
| `ESS_CNSS/` | Fichiers ESS propres à la Caisse Nationale de Sécurité Sociale (CNSS) |
| `ESS_CNSSAP/` | Fichiers ESS propres à la Caisse Nationale de Sécurité Sociale des Agents Publics (CNSSAP) |

## Fichiers disponibles

### ESS_MEPST/ — Gratuité du primaire public
- 2019–2022 : estimations du premier bulletin (tableau 10, note 22), issues des projections de l’EPST.
- `ESS MEPST 2024.xlsm` : classeur reconstitué pour le bulletin à partir de l’annuaire MINEDUC 2023–2024 (tableau 29, p. 57), et non questionnaire transmis par le ministère. Les 19 704 829 inscrits dans le primaire public servent d’approximation des bénéficiaires de la gratuité. Ne pas reporter cet effectif sur 2023 ni le compter dans l’ODD 1.3.1.

### ESS_CNSS/ (2019–2022)
- `ESS CNSS 2019.xlsm`
- `ESS CNSS 2020.xlsm`
- `ESS CNSS 2021.xlsm`
- `ESS CNSS 2022.xlsm`

### ESS_CNSSAP/ (2020–2022)
- `ESS CNSSAP 2020.xlsm`
- `ESS CNSSAP 2021.xlsm`
- `ESS CNSSAP 2022.xlsm`

### ESS_RDC_tous_regimes/
- `ESS RDC tous régimes.xlsx` *(2023)*

## Points d'attention

- **Asymétrie temporelle :** la série CNSS commence en 2019, la série CNSSAP en 2020. À signaler dans toute comparaison inter-régimes.
- **Fichier consolidé :** le fichier `ESS RDC tous régimes.xlsx` couvre l'année **2023**. Il dépasse donc d'un an la série individuelle CNSS/CNSSAP (2022). À noter lors de toute analyse comparative.
- Ces fichiers correspondent au **premier bulletin** ; les ESS du deuxième bulletin seront à déposer ici en remplacement ou en complément.
- Le mode normal de `09_scripts/extraire_ess.py` balaie directement ce dossier `06_sources/ESS/` et traite les fichiers présents par institution/année.
- Le dossier `06_sources/_entrants/` reste la zone de réception recommandée lorsqu'un fichier vient d'arriver : `09_scripts/extraire_ess.py --inbox` détecte l'institution, crée `06_sources/ESS/ESS_<INSTITUTION>/` si nécessaire, importe le fichier puis l'archive dans ce sous-dossier.

## Niveau de fiabilité

Ces fichiers constituent des **sources primaires** issues des institutions nationales. Ils peuvent être cités directement avec mention de l'institution, de l'année et du bulletin de référence.
