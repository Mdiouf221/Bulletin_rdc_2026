# Registre des données et documents sources

<!-- NOTE_INTERNE
Objet du fichier :
Inventorier tous les documents et données disponibles dans 06_sources/, quelle que soit leur source.
Ce registre sert à la fois de mémoire de travail et de base pour la documentation des sources dans les sections et annexes du bulletin.

Règle de travail :
- Ajouter une ligne dans ce registre dès qu'un nouveau document est déposé dans l'un des sous-dossiers.
- Indiquer si le document a été converti en .txt pour lecture par les agents.
- Signaler le niveau de fiabilité de chaque source.
-->

## Organisation des sous-dossiers

| Sous-dossier | Type de source | Contenu attendu |
|---|---|---|
| `institutions/` | **Source primaire — transmission directe** | Données, rapports, statistiques, décrets, lois, règlements et tout document transmis directement par une institution nationale (CNSS, CNSSAP, FNPSS, SESOPA, ministères, etc.) |
| `officielles_web/` | **Source secondaire — officielle en ligne** | Documents officiels retrouvés sur le web : publications d'organisations internationales (OIT, Banque mondiale, INS, UNICEF…), journaux officiels, lois et décrets disponibles en ligne, bases de données publiques |
| `sources_incertaines/` | **Source à traiter avec prudence** | Données issues de sites moins fiables, estimations non documentées, articles de presse, sources à vérifier. À utiliser uniquement à titre indicatif et avec mention explicite dans le texte |

Chaque sous-dossier contient un sous-dossier `_texte/` pour les versions converties en `.txt`, lisibles par les agents.

---

## bulletins_rdc/ — Premier bulletin RDC (référence directe)

Ce dossier contient le premier Bulletin statistique de la protection sociale en RDC. C'est la **référence principale de continuité** pour le présent projet.

| Fichier | Chemin | Type | Description | Période | Converti | Statut |
|---|---|---|---|---|---|---|
| `Bulletin Statistique RDC- premiere édition.pdf` | `06_sources/bulletins_rdc/` | Bulletin officiel | Premier bulletin statistique de la protection sociale en RDC | 2023 | Oui (`_texte/`) | **Disponible** |

> Fichier texte lisible : `06_sources/bulletins_rdc/_texte/Bulletin Statistique RDC- premiere édition.txt`

---

## bulletins_comparaison/ — Bulletins d'autres pays (références de style)

Ces bulletins servent de **références de forme** : structure, mise en page, formulations types. Ne pas en reprendre le fond sans adaptation.

| Fichier | Chemin | Pays | Description | Converti | Statut |
|---|---|---|---|---|---|
| `2º Boletim de Estatísticas da Protecção Social de Angola.txt` | `06_sources/bulletins_comparaison/_texte/` | Angola | 2e bulletin statistique | Oui | **Disponible** |
| `Boletim de Estatísticas da Protecção Social de Angola.txt` | `06_sources/bulletins_comparaison/_texte/` | Angola | 1er bulletin statistique | Oui | **Disponible** |
| `Mozambique_1er_Boletim_Estatistico_Proteccao_Social_2019_v2.txt` | `06_sources/bulletins_comparaison/_texte/` | Mozambique | 1er bulletin 2019 — **doublon** de `Mozambique - 1er Boletim Estatistico da Proteccao Social, 2019.txt` (même contenu, ancien nom = identifiant de téléchargement `55986`) | Oui | **Doublon — à vérifier** |
| `Guinee_Bissau_1er_Boletim_Estatistico_PS_2023.txt` | `06_sources/bulletins_comparaison/_texte/` | Guinée-Bissau | 1er bulletin statistique 2023 | Oui | **Disponible** |
| `Jordan - Statistical Bulletin of Social Protection Indicators, 2020-2021.txt` | `06_sources/bulletins_comparaison/_texte/` | Jordanie | Bulletin indicateurs protection sociale 2020–2021 | Oui | **Disponible** |
| `Mozambique - 1er Boletim Estatistico da Proteccao Social, 2019.txt` | `06_sources/bulletins_comparaison/_texte/` | Mozambique | 1er bulletin 2019 | Oui | **Disponible** |
| `Mozambique - 2e Boletim Estatistico da Proteccao Social, 2020.txt` | `06_sources/bulletins_comparaison/_texte/` | Mozambique | 2e bulletin 2020 | Oui | **Disponible** |
| `Mozambique - 3e Boletim Estatistico da Proteccao Social, 2021.txt` | `06_sources/bulletins_comparaison/_texte/` | Mozambique | 3e bulletin 2021 | Oui | **Disponible** |
| `Sao-Tome-et-Principe - 1er Boletim Estatistico da Proteccao Social.txt` | `06_sources/bulletins_comparaison/_texte/` | Sao Tomé-et-Príncipe | 1er bulletin | Oui | **Disponible** |
| `Timor_Leste_1er_Boletim_Estatistico_PS_2017_2024.txt` | `06_sources/bulletins_comparaison/_texte/` | Timor-Leste | 1er bulletin 2017–2024 | Oui | **Disponible** |
| `Mozambique_VII_Boletim_Estatistico_Proteccao_Social_2025.txt` | `06_sources/bulletins_comparaison/_texte/` | Mozambique | **7e bulletin 2025** (données 2020–2024) — édition la plus récente, référence de style prioritaire pour le bulletin RDC | Oui | **Disponible** |

---

## ESS/ — Fichiers ESS du dernier bulletin (sources primaires institutionnelles)

Ces fichiers sont les tableaux ESS (format OIT) utilisés pour la production du premier Bulletin statistique de la protection sociale en RDC. Ils constituent des **sources primaires**. Ils serviront de base de comparaison et de continuité pour le deuxième bulletin.

> ⚠️ **Note sur la couverture temporelle :** La série CNSS couvre 2019–2022, la série CNSSAP couvre 2020–2022. Cette asymétrie doit être signalée dans les sections analytiques comparatives.
> ⚠️ **Note sur le fichier consolidé :** `ESS RDC tous régimes.xlsx` ne porte pas d'année dans son nom. La période couverte doit être vérifiée à l'ouverture du fichier et précisée dans les citations.

### ESS_CNSS/

| Fichier | Chemin | Institution | Type | Description | Période | Converti | Statut |
|---|---|---|---|---|---|---|---|
| `ESS CNSS 2019.xlsm` | `06_sources/ESS/ESS_CNSS/` | CNSS | Tableau ESS OIT | Données statistiques standardisées CNSS | 2019 | Oui (`_texte/`) | **Disponible** |
| `ESS CNSS 2020.xlsm` | `06_sources/ESS/ESS_CNSS/` | CNSS | Tableau ESS OIT | Données statistiques standardisées CNSS — fichier correct, intégré via PROC-008 le 2026-06-09 | 2020 | Oui (`_texte/ESS_CNSS_2020.txt`) | **Disponible** |
| `ESS CNSS 2020_ANOMALIE.xlsm` | `06_sources/ESS/ESS_CNSS/` | ? | Tableau ESS OIT | **⚠️ ANOMALIE** : nommé CNSS 2020 mais contenu CNSSAP (feuille "CNSAP Régime de base") — conservé à titre de traçabilité | 2020 (?) | Oui (`_texte/ESS_CNSS_2020_ANOMALIE.txt`) | **Archivé — ne pas citer** |
| `ESS CNSS 2021.xlsm` | `06_sources/ESS/ESS_CNSS/` | CNSS | Tableau ESS OIT | Données statistiques standardisées CNSS | 2021 | Oui (`_texte/`) | **Disponible** |
| `ESS CNSS 2022.xlsm` | `06_sources/ESS/ESS_CNSS/` | CNSS | Tableau ESS OIT | Données statistiques standardisées CNSS | 2022 | Oui (`_texte/`) | **Disponible** |
| `ESS CNSS 2023.xlsm` | `06_sources/ESS/ESS_CNSS/` | CNSS | Tableau ESS OIT | Données statistiques standardisées CNSS — intégré via PROC-008 (mode `--inbox`) le 2026-09-02 | 2023 | Oui (`_texte/`) | **Disponible** |
| `ESS CNSS 2024.xlsm` | `06_sources/ESS/ESS_CNSS/` | CNSS | Tableau ESS OIT | Données statistiques standardisées CNSS — intégré via PROC-008 (mode `--inbox`) le 2026-09-02 | 2024 | Oui (`_texte/`) | **Disponible** |

### ESS_CNSSAP/

| Fichier | Chemin | Institution | Type | Description | Période | Converti | Statut |
|---|---|---|---|---|---|---|---|
| `ESS CNSSAP 2020.xlsm` | `06_sources/ESS/ESS_CNSSAP/` | CNSSAP | Tableau ESS OIT | Données statistiques standardisées CNSSAP — 1 régime (pensions) — date interne affiche 2022 | 2020 | Oui (`_texte/`) | **Disponible** |
| `ESS CNSSAP 2021.xlsm` | `06_sources/ESS/ESS_CNSSAP/` | CNSSAP | Tableau ESS OIT | Données statistiques standardisées CNSSAP — 1 régime (pensions) — date interne affiche 2022 | 2021 | Oui (`_texte/`) | **Disponible** |
| `ESS CNSSAP 2022.xlsm` | `06_sources/ESS/ESS_CNSSAP/` | CNSSAP | Tableau ESS OIT | Données statistiques standardisées CNSSAP — 2 régimes (pensions + réforme du transfert) | 2022 | Oui (`_texte/`) | **Disponible** |
| `ESS CNSSAP 2025.xlsm` | `06_sources/ESS/ESS_CNSSAP/` | CNSSAP | Tableau ESS OIT | Données statistiques standardisées CNSSAP — 4 régimes (base, complémentaire, risques professionnels, réforme de basculement) — intégré via PROC-008 (mode `--inbox`) le 2026-10-11 | 2025 | Oui (`_texte/ESS_CNSSAP_2025_metadata.txt`) | **Disponible — à valider** |

### ESS_DEP_SANTE/

| Fichier | Chemin | Institution | Type | Description | Période | Converti | Statut |
|---|---|---|---|---|---|---|---|
| `DEP_SANTE_ESS_2025.xlsm` | `06_sources/ESS/ESS_DEP_SANTE/` | DEP-SANTÉ | Tableau ESS OIT | Transmission directe. Le rapport de validation ne détecte aucune ligne de régime valide dans l'inventaire ; fichier archivé sans import dans la base ESS. | 2025 | Oui (`_texte/DEP_SANTE_ESS_2025_metadata.txt`) | **À vérifier — import bloqué** |

### ESS_RDC_tous_regimes/

| Fichier | Chemin | Institution | Type | Description | Période | Converti | Statut |
|---|---|---|---|---|---|---|---|
| `ESS RDC tous régimes.xlsx` | `06_sources/ESS/ESS_RDC_tous_regimes/` | Compilation multi-régimes | Tableau ESS OIT consolidé | 15 régimes : CNSS (3), CNSSAP (3), FSS (5), MESP, MINAS, MEPST, STEP/IDA | 2023 | Oui (`_texte/`) | **Disponible** |

### ESS_TRESOR/ — Estimations provisoires

| Fichier | Chemin | Institution technique | Type | Description | Période | Métadonnées | Statut |
|---|---|---|---|---|---|---|---|
| `EST TRESOR 2019.xlsm` | `06_sources/ESS/ESS_TRESOR/` | TRESOR | Estimation au format ESS | Résiduel provisoire de l'emploi public hors dispositifs observés ; bénéficiaires N/D | 2019 | `EST_TRESOR_2019_metadata.txt` | **Estimation — à réviser** |
| `EST TRESOR 2020.xlsm` | `06_sources/ESS/ESS_TRESOR/` | TRESOR | Estimation au format ESS | Résiduel provisoire de l'emploi public hors dispositifs observés ; bénéficiaires N/D | 2020 | `EST_TRESOR_2020_metadata.txt` | **Estimation — à réviser** |
| `EST TRESOR 2021.xlsm` | `06_sources/ESS/ESS_TRESOR/` | TRESOR | Estimation au format ESS | Résiduel provisoire de l'emploi public hors dispositifs observés ; bénéficiaires N/D | 2021 | `EST_TRESOR_2021_metadata.txt` | **Estimation — à réviser** |
| `EST TRESOR 2022.xlsm` | `06_sources/ESS/ESS_TRESOR/` | TRESOR | Estimation au format ESS | Résiduel provisoire de l'emploi public hors dispositifs observés ; bénéficiaires N/D | 2022 | `EST_TRESOR_2022_metadata.txt` | **Estimation — à réviser** |
| `EST TRESOR 2023.xlsm` | `06_sources/ESS/ESS_TRESOR/` | TRESOR | Estimation au format ESS | Résiduel provisoire de l'emploi public hors dispositifs observés ; bénéficiaires N/D | 2023 | `EST_TRESOR_2023_metadata.txt` | **Estimation — à réviser** |
| `EST TRESOR 2024.xlsm` | `06_sources/ESS/ESS_TRESOR/` | TRESOR | Estimation au format ESS | Résiduel provisoire de l'emploi public hors dispositifs observés ; bénéficiaires N/D | 2024 | `EST_TRESOR_2024_metadata.txt` | **Estimation — à réviser** |

### ESS_MESP/

| Fichier | Chemin | Institution | Type | Description | Période | Converti | Statut |
|---|---|---|---|---|---|---|---|
| `ESS_MESP_2019.xlsm` | `06_sources/ESS/ESS_MESP/` | MESP | Tableau ESS OIT | Données statistiques standardisées MESP (Mutuelle des Enseignants) — 1 régime, 1 prestation | 2019 | Non (métadonnées non créées à ce stade) | **Disponible — non converti** |
| `ESS_MESP_2020.xlsm` | `06_sources/ESS/ESS_MESP/` | MESP | Tableau ESS OIT | Données statistiques standardisées MESP — 1 régime, 1 prestation | 2020 | Non (métadonnées non créées à ce stade) | **Disponible — non converti** |
| `ESS_MESP_2021.xlsm` | `06_sources/ESS/ESS_MESP/` | MESP | Tableau ESS OIT | Données statistiques standardisées MESP — 1 régime, 1 prestation | 2021 | Non (métadonnées non créées à ce stade) | **Disponible — non converti** |
| `ESS_MESP_2022.xlsm` | `06_sources/ESS/ESS_MESP/` | MESP | Tableau ESS OIT | Données statistiques standardisées MESP — 1 régime, 1 prestation | 2022 | Non (métadonnées non créées à ce stade) | **Disponible — non converti** |
| `ESS_MESP_2023.xlsm` | `06_sources/ESS/ESS_MESP/` | MESP | Tableau ESS OIT | Données statistiques standardisées MESP — intégré via PROC-008 (mode `--inbox`) le 2026-09-02 | 2023 | Oui (`_texte/`) | **Disponible** |
| `ESS_MESP_2024.xlsm` | `06_sources/ESS/ESS_MESP/` | MESP | Tableau ESS OIT | Données statistiques standardisées MESP — intégré via PROC-008 (mode `--inbox`) le 2026-09-02 | 2024 | Oui (`_texte/`) | **Disponible** |
| `ESS_MESP_2025.xlsm` | `06_sources/ESS/ESS_MESP/` | MESP | Tableau ESS OIT | Données statistiques standardisées MESP — intégré via PROC-008 (mode `--inbox`) le 2026-09-02 | 2025 | Oui (`_texte/`) | **Disponible** |

> Note : les fichiers 2019-2022 étaient déjà présents en base avant le dépôt du 2026-09-02. Des versions de taille légèrement différente pour ces mêmes années ont été déposées le 2026-09-02 dans `06_sources/_entrants/MESP/` ; sur décision de l'utilisateur, elles n'ont pas remplacé les versions existantes et ont été supprimées sans être conservées. Les fiches de métadonnées 2019-2022 restent à créer.

### ESS_SESOPA/

| Fichier | Chemin | Institution | Type | Description | Période | Converti | Statut |
|---|---|---|---|---|---|---|---|
| `ESS_SESOPA_2019.xlsm` | `06_sources/ESS/ESS_SESOPA/` | SESOPA | Tableau ESS OIT | Données statistiques standardisées SESOPA (parlementaires) — 5 régimes — intégré via PROC-008 (mode `--inbox`) le 2026-09-02 | 2019 | Oui (`_texte/`) | **Disponible** |
| `ESS_SESOPA_2020.xlsm` | `06_sources/ESS/ESS_SESOPA/` | SESOPA | Tableau ESS OIT | Données statistiques standardisées SESOPA — 5 régimes — intégré via PROC-008 (mode `--inbox`) le 2026-09-02 | 2020 | Oui (`_texte/`) | **Disponible** |
| `ESS_SESOPA_2021.xlsm` | `06_sources/ESS/ESS_SESOPA/` | SESOPA | Tableau ESS OIT | Données statistiques standardisées SESOPA — 5 régimes — intégré via PROC-008 (mode `--inbox`) le 2026-09-02 | 2021 | Oui (`_texte/`) | **Disponible** |
| `ESS_SESOPA_2022.xlsm` | `06_sources/ESS/ESS_SESOPA/` | SESOPA | Tableau ESS OIT | Données statistiques standardisées SESOPA — 5 régimes — intégré via PROC-008 (mode `--inbox`) le 2026-09-02 | 2022 | Oui (`_texte/`) | **Disponible** |
| `ESS_SESOPA_2023.xlsm` | `06_sources/ESS/ESS_SESOPA/` | SESOPA | Tableau ESS OIT | Données statistiques standardisées SESOPA — 5 régimes — intégré via PROC-008 (mode `--inbox`) le 2026-09-02 | 2023 | Oui (`_texte/`) | **Disponible** |
| `ESS_SESOPA_2024.xlsm` | `06_sources/ESS/ESS_SESOPA/` | SESOPA | Tableau ESS OIT | Données statistiques standardisées SESOPA — 5 régimes — intégré via PROC-008 (mode `--inbox`) le 2026-09-02 | 2024 | Oui (`_texte/`) | **Disponible** |
| `ESS_SESOPA_2025.xlsm` | `06_sources/ESS/ESS_SESOPA/` | SESOPA | Tableau ESS OIT | Données statistiques standardisées SESOPA — 5 régimes — intégré via PROC-008 (mode `--inbox`) le 2026-09-02 | 2025 | Oui (`_texte/`) | **Disponible** |
| `ESS_SESOPA_2026.xlsm` | `06_sources/ESS/ESS_SESOPA/` | SESOPA | Tableau ESS OIT | Données statistiques standardisées SESOPA — déjà en base avant le dépôt du 2026-09-02 | 2026 | Non (métadonnées non créées à ce stade) | **Disponible — non converti** |

> Note : le sigle SESOPA désignait de façon incohérente trois définitions différentes ailleurs dans le bulletin (Annexe B, liste d'ouverture : « Service de Santé de la Police Nationale » ; titre de la fiche B.6 : « Service Autonome de Sécurité Sociale des Parlementaires » ; Liste des sigles : « Service de Sécurité Sociale des Parlementaires »). Corrigé le 2026-09-02 après recherche documentaire (presse congolaise Congoprofond.net + plateforme de suivi parlementaire Talatala.cd, citant une proposition de loi du 12/08/2022 modifiant « la loi portant régime spécial de sécurité sociale des parlementaires ») : la définition retenue et harmonisée dans tout le bulletin est **SESOPA = Service de Sécurité Sociale des Parlementaires** (sans « Autonome »), cohérente avec le contenu des fichiers ESS (régimes de pension, maladie, décès, risques et maternité des parlementaires). Aucune preuve trouvée d'un lien réel avec la Police nationale. Référence légale exacte (n° de loi, date JO) non retrouvée à ce stade.

---

## institutions/ — Documents transmis par les institutions

| Fichier | Chemin | Institution | Type | Description | Période | Converti | Statut |
|---|---|---|---|---|---|---|---|
| `MINEDUC_Annuaire_statistique_2023-2024.pdf` | `06_sources/institutions/` | Ministère de l’Éducation nationale et Nouvelle Citoyenneté, DIGE | Annuaire statistique | Effectifs inscrits dans le primaire public (tableau 29, p. 57) ; distincts des projections de bénéficiaires de la gratuité | Année scolaire 2023–2024 | Oui | Source primaire |

---

## officielles_web/ — Documents officiels trouvés en ligne

| Fichier | Chemin | Source | Type | Description | Lien d'origine | Période | Converti | Statut |
|---|---|---|---|---|---|---|---|---|
| `WFP_RDC_rapport_annuel_2019.pdf` | `06_sources/officielles_web/` | PAM | Rapport annuel RDC | Alimentation scolaire : récit p. 3, réalisations sur site p. 29 | https://executiveboard.wfp.org/document_download/WFP-0000113901 | 2019 | Oui | Archivé et vérifié |
| `WFP_RDC_rapport_annuel_2020.pdf` | `06_sources/officielles_web/` | PAM | Rapport annuel RDC | Alimentation scolaire : récit p. 3, réalisations sur site et rations à emporter p. 35 | https://executiveboard.wfp.org/document_download/WFP-0000125414 | 2020 | Oui | Archivé et vérifié |
| `RDC_Code_travail_2002.pdf` | `06_sources/officielles_web/` | RDC, Journal officiel | Loi n° 015/2002 | Version initiale : soins, incapacité, maternité, décès et congés ; lire avec la loi modificative | https://annuairetravail.gouv.cd/admin/pdf_storage/code-du-travail-2002_694dd6b8c1741.pdf | 2002 | Oui | Actif (archive) |
| `RDC_Modification_code_travail_2016.pdf` | `06_sources/officielles_web/` | RDC, Journal officiel | Loi n° 16/010 | Modifications du Code, notamment art. 7, 62 et 129 | https://annuairetravail.gouv.cd/admin/pdf_storage/loi-n-16-010-du-juillet-2016-modifiant-et-compl-tant-la-loi-n-015-2002-portant-code-de-travail_6957fa9c4a5b2.pdf | 2016 | Oui | Actif (archive) |
| `RDC_Regime_general_securite_sociale_2016.pdf` | `06_sources/officielles_web/` | RDC, Journal officiel | Loi n° 16/009 | Familles et maternité, risques professionnels et pensions ; distinguer financement et service | https://annuairetravail.gouv.cd/admin/pdf_storage/loi-sur-la-cnss_694bfeb47b1cd.pdf | 2016 (recueil 2019) | Oui | Actif (archive) |
| `ONU_WPP_2024_RDC_population.txt` | `06_sources/officielles_web/` | Division de la population des Nations Unies | Base de données / rapport | Estimations et projections de population pour la RDC : population totale, structure par âge, urbanisation, densité, taux de croissance | https://population.un.org/wpp/ | 2024 | Oui | **Disponible** |
| `UNFPA_World_Population_Dashboard_RDC_2024.txt` | `06_sources/officielles_web/` | UNFPA | Tableau de bord statistique | Part de la population 0–14 ans, indicateurs démographiques RDC | https://www.unfpa.org/data/world-population/CD | 2024 | Oui | **Disponible** |
| `BanqueMondiale_WDI_RDC_PIB_2023.txt` | `06_sources/officielles_web/` | Banque mondiale | Base de données WDI | PIB, RNB/habitant, pauvreté, emploi informel, dépenses santé, couverture protection sociale | https://data.worldbank.org/country/CD | 2023–2024 | Oui | **Disponible** |
| `FMI_WEO_RDC_croissance_pib_pib_habitant_2024.txt` | `06_sources/officielles_web/` | FMI | Base de données macroéconomique | Croissance du PIB réel (2021–2024) et série PIB/habitant WEO | https://www.imf.org/external/datamapper/ | 2021–2024 | Oui | **Disponible** |
| `INS_RDC_ECVM_pauvrete_inegalites_2024.txt` | `06_sources/officielles_web/` | INS-RDC | Publication/statistiques nationales | Niveau de pauvreté et inégalités (ECVM 2024 et tableau de bord INS) | https://ins.gouv.cd/statistiques/pauvrete | 2024 | Oui | **Disponible** |
| `OIT_ILOSTAT_RDC_emploi_secteur_chomage_2021_2024.txt` | `06_sources/officielles_web/` | OIT, ILOSTAT | Base de données travail | Emploi agricole (total et sexe) et chômage BIT (15+) pour la RDC | https://ilostat.ilo.org/data/ | 2021–2024 (informalité : 2020) | Oui | **Disponible** |
| `OIT_ILOSTAT_RDC_ODD131_couverture_2022.txt` | `06_sources/officielles_web/` | OIT, ILOSTAT | Extraction API | Valeur publiée par l'OIT de l'indicateur ODD 1.3.1 pour la RDC (5,2 % en 2022) et détail par contingence — utilisée pour la comparaison avec le calcul du bulletin (section 4.9) | https://rplumber.ilo.org/data/indicator/?id=SDG_0131_SEX_SOC_RT_A&ref_area=COD&format=.csv | 2022 (consulté 2026-09-03) | Oui | **Disponible** |
| `ONU_OIT_ODD131_comparaison_2026.json` | `06_sources/officielles_web/` | OIT via ONU | Extraction API, série SI_COV_BENFTS | Dernières observations pour le tableau 5.3 (Angola, Mozambique, Afrique subsaharienne, monde) | https://unstats.un.org/SDGAPI/v1/sdg/Series/Data?seriesCode=SI_COV_BENFTS&areaCode=24&areaCode=508&areaCode=202&areaCode=1&pageSize=500 | 2022–2023 (consulté le 20 novembre 2026) | Oui | **Disponible** |
| `OIT_ILOSTAT_RDC_salaries_secteur_public_2020.json` | `06_sources/officielles_web/` | OIT, ILOSTAT | Extraction API | Nombre de salariés du secteur public en RDC ; une seule observation disponible pour 2019–2025 | https://rplumber.ilo.org/data/indicator/?id=EMP_TEMP_SEX_STE_INS_NB&ref_area=COD&timefrom=2019&timeto=2025&sex=SEX_T&classif1=STE_AGGREGATE_EES&classif2=INS_SECTOR_PUB&format=json | 2020 | Oui (`_texte/` : métadonnées) | **Disponible** |
| `FAO_RDC_agriculture_emploi.txt` | `06_sources/officielles_web/` | FAO | Base de données / profil pays | Part de l'agriculture dans l'emploi (~68 %), sécurité alimentaire RDC | https://www.fao.org/faostat/ | 2022–2023 | Oui | **Disponible** |
| `BIT_World_Social_Protection_Report_2020-22.txt` | `06_sources/officielles_web/` | BIT / OIT | Rapport mondial | Définition de la protection sociale, indicateurs mondiaux de couverture, cadre ODD 1.3.1 | https://www.ilo.org/wcmsp5/groups/public/---dgreports/---dcomm/---publ/documents/publication/wcms_817572.pdf | 2021 (rapport 2020–22) | Oui | **Disponible** |
| `RDC_SNPS_2016.txt` | `06_sources/officielles_web/` | Gouvernement RDC — PNPS | Document de politique nationale | Stratégie nationale de la protection sociale (SNPS) : vision 2030, 3 axes stratégiques, cadre juridique | Transmission institutionnelle / Archives PNPS | 2016 | Oui | **Disponible** |
| `MINAS_SNPS-NC_RDC_2025-2029.pdf` | `06_sources/officielles_web/` | MINAS — Gouvernement RDC | Stratégie nationale | Axes stratégiques et programmation 2025–2029 de la protection sociale non contributive | https://minas.gouv.cd/wp-content/uploads/2026/07/SNPS-NC-18x248-.pdf-VF.pdf | 2025–2029 | Oui (172 pages, texte extrait) | **Disponible ; adoption formelle à confirmer** |
| `MINAS_validation_SNPS-NC_RDC_2025.html` | `06_sources/officielles_web/` | MINAS — CCOM/CP/CSPP-MINAS | Page institutionnelle | Validation technique de la SNPS-NC en mai 2025 et étapes annoncées pour son adoption | https://minas.gouv.cd/affaires-sociales-validation-de-la-strategie-de-protection-sociale-non-contributive-2025-2029-en-rdc-une-etape-decisive-vers-une-protection-equitable-et-inclusive/ | 2025 | Oui (texte extrait) | **Disponible ; adoption officielle non confirmée** |
| `CNSS_RDC_branches_prestations.txt` | `06_sources/officielles_web/` | CNSS | Site officiel institutionnel | Branches couvertes par la CNSS : accidents du travail, prestations familiales/maternité, vieillesse/invalidité/survivants | https://www.cnss.cd/ | 2026 (consulté) | Oui | **Disponible** |
| `CNSSAP_RDC_branches_prestations.txt` | `06_sources/officielles_web/` | CNSSAP | Site officiel institutionnel | Branches couvertes par la CNSSAP : pensions, risques professionnels, prestations aux familles ; textes légaux fondateurs | https://www.cnssap.cd/qui-sommes-nous/ | 2026 (consulté) | Oui | **Disponible** |
| `MSPHPS_RDC_programmes_sante.txt` | `06_sources/officielles_web/` | Ministère de la Santé publique, de l’Hygiène et de la Prévoyance sociale (RDC) | Fiche de source web | Programmes de lutte contre les maladies transmissibles | https://sante.gouv.cd/programme/programmes-de-lutte-contre-les-maladies-transmissibles | s.d. | Oui (fiche) | Disponible |
| `UNICEF_RDC_calendrier_vaccinal.txt` | `06_sources/officielles_web/` | UNICEF RDC | Fiche de source web | Calendrier vaccinal pour les enfants de 0 à 15 mois | https://www.unicef.org/drcongo/calendrier-vaccinal-enfants-rdc | s.d. | Oui (fiche) | Disponible |
| `OMS_RDC_soins_primaires_Kivu_2025.txt` | `06_sources/officielles_web/` | Organisation mondiale de la Santé (OMS), Bureau régional de l’Afrique | Fiche de source web | RDC : l’OMS appuie la continuité des services de santé à l’Est | https://www.afro.who.int/node/21661 | 24 juin 2025 | Oui (fiche) | Disponible |
| `FSS_RDC_produits_regimes.txt` | `06_sources/officielles_web/` | FSS, Primature, ministère de la Santé | Fiche de sources institutionnelles | Produits du FSS ; financement de Kobota Ofele ; décret 25/046 sur l’affiliation obligatoire ; distinction entre cotisation prévue et encaissement documenté | https://fss.cd/ (références complémentaires dans la fiche) | 2023–2026 | Oui | **Disponible** |
| `PAM_RDC_programmes_transferts_2026.txt` | `06_sources/officielles_web/` | PAM | Site officiel institutionnel | Transferts sans conditions (4 037 575 bénéficiaires 2021 ; 3 795 530 en 2022 ; 1,3 M dans l'Est depuis janv. 2026) ; cantines scolaires pilote (2023) ; nutrition | https://www.wfp.org/countries/democratic-republic-congo | 2021–2026 | Oui | **Disponible** |
| `WFP_RDC_rapport_annuel_2021.pdf` | `06_sources/officielles_web/` | PAM | Rapport annuel pays | Alimentation scolaire : 226 000 enfants ayant reçu des repas scolaires communautaires | https://docs.wfp.org/api/documents/WFP-0000138022/download/ | 2021 | Oui (`_texte/` et métadonnées) | **Disponible** |
| `WFP_RDC_rapport_annuel_2022.pdf` | `06_sources/officielles_web/` | PAM | Rapport annuel pays | Alimentation scolaire : 222 800 enfants ayant reçu des repas nutritifs et équilibrés | https://docs.wfp.org/api/documents/WFP-0000147935/download/ | 2022 | Oui (`_texte/` et métadonnées) | **Disponible** |
| `WFP_RDC_rapport_annuel_2023.pdf` | `06_sources/officielles_web/` | PAM | Rapport annuel pays | Alimentation scolaire : 237 000 enfants ; intervention dans quatre provinces | https://docs.wfp.org/api/documents/WFP-0000157699/download/ | 2023 | Oui (`_texte/` et métadonnées) | **Disponible** |
| `WFP_RDC_rapport_annuel_2024.pdf` | `06_sources/officielles_web/` | PAM | Rapport annuel pays | Alimentation scolaire : 272 000 enfants, valeur narrative retenue ; le tableau détaillé indique 194 636 enfants servis sur site ; intervention dans six provinces | https://docs.wfp.org/api/documents/WFP-0000165346/download/ | 2024 | Oui (`_texte/` et métadonnées) | **Disponible avec réserve** |
| `WFP_RDC_rapport_annuel_2025.pdf` | `06_sources/officielles_web/` | PAM | Rapport annuel pays | Alimentation scolaire : 145 030 élèves du primaire ayant reçu des repas chauds sur site dans cinq provinces ; hors personnel d'appui et rations à emporter | https://docs.wfp.org/api/documents/WFP-0000172856/download/ | 2025 | Oui (`_texte/` et métadonnées) | **Disponible** |
| `PAM_RDC_plan_strategique_pays_2021-2024.pdf` | `06_sources/officielles_web/` | PAM | Plan stratégique de pays | Cadre de planification des transferts alimentaires et monétaires, de la nutrition et de l'alimentation scolaire ; le tableau inclut une valeur de 115 000 pour un groupe d'activité en 2024, sans confirmer un résultat au premier trimestre 2025 | https://executiveboard.wfp.org/document_download/WFP-0000119504 | 2021–2024 | Non (PDF archivé) | **Disponible avec réserve** |
| `PAM_RDC_page_officielle_2026.txt` | `06_sources/officielles_web/` | PAM | Page officielle archivée | Description des activités PAM en RDC : aide alimentaire, transferts monétaires, assistance nutritionnelle, repas scolaires et résilience ; la page ne fournit pas les séries historiques 2021–2022 | https://www.wfp.org/countries/democratic-republic-congo | Consultée le 2026-11-08 | Oui | **Disponible avec réserve** |
| `Banque_mondiale_STEP_RDC_2023.txt` | `06_sources/officielles_web/` | Banque mondiale | Résultats de projet | Projet STEP : 530 000 bénéficiaires directs de transferts ou THIMO entre février 2014 et décembre 2022 ; plus de 200 000 femmes ; 93 millions USD versés | https://www.banquemondiale.org/fr/results/2023/02/10/providing-safety-nets-for-the-most-vulnerable-in-the-democratic-republic-of-congo-incremental-steps-with-a-large-footpri | 2014–2022 | Oui | **Disponible** |
| `UNICEF_Nsele_transferts_RDC.txt` | `06_sources/officielles_web/` | UNICEF, PAM et FAO | Évaluation de programme | Transferts monétaires à Nsele : environ 23 000 ménages dans la phase initiale, puis environ 16 000 ménages vulnérables dans la phase de protection sociale ; programme ponctuel | https://drcongo.un.org/fr/265954-l%E2%80%99impact-de-l%E2%80%99intervention-en-transferts-mon%C3%A9taires-dans-la-commune-de-nsele-%C3%A0-kinshasa | Périodes de 3 puis 6 mois ; année non indiquée sur la page | Oui | **Disponible** |
| `UNICEF_RDC_evaluation_transferts_monetaires_2024_FR.pdf` | `06_sources/officielles_web/` | UNICEF Innocenti | Rapport d'évaluation | Évaluation de l'intervention localisée de transferts monétaires à Nsele ; ne confirme pas les chiffres nationaux 2024–2025 de la note de recherche | https://www.unicef.org/drcongo/media/11301/file/COD-Innocenti-GRASSP-DRC-Cash-transfers-2024-FR.pdf | Intervention de neuf mois | Non (PDF archivé) | **Disponible avec réserve** |
| `RDC_programmes_non_contributifs_gouvernementaux.txt` | `06_sources/officielles_web/` | Gouvernement RDC + Banque mondiale | Synthesis / sources officielles | STEP Phase III (470 000 bénéficiaires transferts + 150 000 THIMO, clôture en juin 2025) ; gratuité enseignement primaire ; gratuité maternité ; PNPS | Sources multiples (Banque mondiale, MEPST, MINAS) | 2016–2025 | Oui | **Disponible** |
| `RDC_Loi_organique_06_020_statut_magistrats_2006.pdf` | `06_sources/officielles_web/` | Journal officiel RDC | Texte juridique | Loi organique portant statut des magistrats : abrogation de l'ordonnance-loi 88/056 et prestations statutaires | https://droitcongolais.info/files/150.10.06-Loi-du-10-octobre-2006_Magistrats.pdf | 2006 | Oui | **Disponible** |
| `UNICEF_RDC_transferts_monetaires_2021-2022.txt` | `06_sources/officielles_web/` | UNICEF + FAO | Données programmes humanitaires | Cash+Nutrition Tanganyika 2021 (226 648 enfants) ; transferts UNICEF+FAO 2022 (4 000 ménages vulnérables) | Premier bulletin RDC (2023) citant données UNICEF/FAO | 2021–2022 | Oui | **Disponible** |

### ESS — CGAT / mutuelles de santé volontaire

| Fichier | Source | Type | Description | Année | Niveau de fiabilité | Statut |
|---|---|---|---|---|---|---|
| `ESS_CGAT_2024.xlsm` | `06_sources/ESS/ESS_CGAT/` | CGAT | Trois rubriques géographiques : Kinshasa, Kongo-Central et Goma ; effectifs de cotisants et bénéficiaires ; montants financiers en dollars non convertis | 2024 | Source primaire transmise dans le cadre de l’atelier de validation | **Intégré** |
| `ESS_CGAT_2025.xlsm` | `06_sources/ESS/ESS_CGAT/` | CGAT | Trois rubriques géographiques : Kinshasa, Kongo-Central et Goma ; effectifs de cotisants et bénéficiaires ; montants financiers en dollars non convertis | 2025 | Source primaire transmise dans le cadre de l’atelier de validation | **Intégré** |
| `CGAT_POMUCO_presentation_2026.docx` | `06_sources/institutions/CGAT/` | POMUCO et CGAT | Présentation institutionnelle ; périmètre, cadre juridique et agrégats 2021–2025 ; utilisée pour confirmer les totaux 2024–2025 | 2026 | Source primaire institutionnelle, à valider | **Archivé et converti en texte** |

---

## sources_incertaines/ — Sources à utiliser avec prudence

| Fichier | Source | Type | Description | Lien d'origine | Niveau de fiabilité | Converti | Statut |
|---|---|---|---|---|---|---|---|
| `ACP_RDC_traitement_VIH_2023.txt` | Agence congolaise de presse (ACP), déclaration du directeur du Programme national de lutte contre le sida | Fiche de source web | RDC : plus de 400.000 personnes vivant avec le VIH accèdent au traitement antirétroviral | https://acp.cd/science-sante-environnement/rdc-plus-de-400-000-personnes-vivant-avec-le-vih-accedent-au-traitement-antiretroviral/ | 5 (presse) | Oui (fiche) | Disponible |
| `ACP_RDC_tuberculose_2025.txt` | Agence congolaise de presse (ACP), déclaration d’un responsable du Programme national de lutte contre la tuberculose | Fiche de source web | Tuberculose : 1 050 patients attendus au dépistage gratuit dans un camp militaire de Kinshasa | https://acp.cd/science-sante-environnement/tuberculose-1-050-patients-attendus-au-depistage-gratuit-dans-un-camp-militaire-de-kinshasa/ | 5 (presse) | Oui (fiche) | Disponible |
| `DonneesMondiales_RDC_taux_natalite_2019_2024.txt` | DonnéesMondiales.com | Page web non institutionnelle | Taux bruts de natalité RDC 2019–2024, utilisés avec les populations INS pour estimer les naissances vivantes du dénominateur maternité, hors 2020 | https://www.donneesmondiales.com/afrique/congo-kinshasa/croissance-population.php | Niveau 5 — à confirmer | Oui | **Disponible avec réserve** |
| `Radio_Okapi_fonction_publique_chiffres_2026.txt` | Radio Okapi, citant le rapport gouvernemental « La Fonction publique en chiffres » | Article de presse relayant un rapport gouvernemental | Agents de l'État rémunérés : 1 805 000 (2020), 1 727 000 (2024), 1 867 000 (2025) ; utilisé avec réserve pour l'hypothèse TRESOR 2024 | https://www.radiookapi.net/2026/05/15/actualite/politique/plus-dun-million-dagents-de-letat-remuneres-sur-plus-de-deux-millions | À confirmer par le rapport primaire | Oui | **Disponible avec réserve** |
| `MESP_ayants_droit_declaration_direction_2025.html` | 7SUR7.CD, citant la direction de la MESP | Article de presse | Déclaration sur la prise en charge de trois enfants, portée à six lorsque les deux conjoints sont enseignants affiliés | https://7sur7.cd/2025/07/30/rdc-avec-pres-de-195000-enseignants-deja-identifies-la-mutuelle-de-sante-mesp-poursuit | Niveau 5 — à confirmer par un règlement MESP | Oui | **Disponible avec réserve** |

---

## Instructions pour les agents

- **Ne jamais citer une donnée sans indiquer son sous-dossier source et son niveau de fiabilité.**
- Les données de `institutions/` peuvent être citées comme sources primaires.
- Les données de `officielles_web/` peuvent être citées comme sources secondaires avec mention de l'organisation et de l'année.
- Les données de `sources_incertaines/` doivent être présentées avec une réserve explicite : *« Selon une estimation non confirmée… »* ou *« D'après une source à confirmer… »*
- Pour convertir un PDF en texte lisible : relancer `09_scripts/convertir_pdf_en_texte.py` après dépôt.
