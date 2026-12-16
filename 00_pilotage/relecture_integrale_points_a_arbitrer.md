# Relecture intégrale — Points à arbitrer

<!-- NOTE_INTERNE
Objet du fichier :
Consigner les constats de la relecture intégrale du 3 septembre 2026 qui ne peuvent pas être corrigés
directement parce qu'ils comportent une incertitude de fond (donnée, définition, périmètre, source).
Les corrections manifestes (fautes, liens cassés, typographie) ont été appliquées directement et sont
tracées dans `00_pilotage/journal_modifications.md`.

Règle : ne rien trancher ici sans vérification auprès de la source (institution, INS, OIT).

Statut : rédigé — 2026-09-03
-->

## Priorité n° 1 — Obtenir l’ESS 2025 de la CNSS

Au 20 novembre 2026, **la CNSS n’a pas transmis d’ESS pour l’exercice 2025**. Les données manquantes ne doivent pas être interprétées comme une absence de prestations. En particulier, le taux de couverture des enfants pour 2025 (0,2 %) ne comprend pas les allocations familiales de la CNSS, contrairement au taux de 2024 (2,1 %). Cet écart ne permet pas de mesurer la baisse réelle de la couverture.

**Action prioritaire :** relancer la CNSS pour obtenir l’ESS 2025. Dès réception, recalculer les indicateurs concernés et actualiser les tableaux, les graphiques et les commentaires du bulletin.

## Méthode

### ODD — points restant à suivre après les arbitrages du 19 novembre 2026

**Confirmations à obtenir auprès des sources**

| Interlocuteur | Vérification encore ouverte |
|---|---|
| CNSSAP | Rapprocher les ESS et l’annuaire : dates d’arrêté, catégories de cotisants, classement des retraites et des pensions de survivants, périmètres comptables et unités. Les valeurs ESS restent retenues ; le détail par année figure ci-dessous. |
| CNSS | Confirmer si les effectifs d’allocataires de 2021 et 2023 sont deux observations indépendantes ; préciser le périmètre du total des risques professionnels en 2024 et la couverture des déclarations de maternité. |
| INS et sources démographiques | Pour C.5, vérifier le champ de la série historique de population active de 15 ans et plus, sans y raccorder une série OIT en 2025. Pour C.9, rechercher un décompte direct des résidents de 15–64 ans pour vérifier l’approximation historique. Pour C.3, retrouver la source primaire des taux de natalité et documenter le champ de l’enregistrement de 2020, sans réintroduire ce chiffre dans le calcul. |
| Sources de l’emploi public et de l’assistance | Confirmer la comparabilité des effectifs d’emploi public utilisés dans l’estimation Trésor. Pour le PAM, le total 2024 est expliqué par les deux modalités de distribution ; seul le dédoublonnage des personnes, entre modalités et avec les prestations familiales, n’est pas établi. |

**Décisions déjà prises : application ou contrôle restant à faire** (pas de nouvel arbitrage requis).

- **C.1, C.2 et C.8 :** vérifier dans le tableau de bord puis dans le bulletin que les cotisants du complémentaire CNSSAP ne sont pas ajoutés au régime de base ; que les 998 orphelins de 2025 (448 + 550) sont comptés une seule fois dans chaque indicateur concerné ; et que les bénéficiaires de l’alimentation scolaire sont bien repris dans C.8.
- **Dénominateurs 2025 :** vérifier que C.1, C.2, C.3, C.5, C.7 et C.9 prolongent chacun l’effectif 2024 au TCAM de leur propre série 2019–2024. Pour la maternité, la source mixte est voulue : projeter les naissances estimées, sans reconduire le taux de natalité.
- **Données manquantes :** le dénominateur C.4 vaut 3 % de la population C.1 projetée ; le taux reste `N/D` faute de numérateur. Pour C.8, vérifier la soustraction des numérateurs C.7 et C.9 à la population C.1. Ces numérateurs manquent en 2025 : ni le dénominateur ni le taux C.8 ne sont disponibles. Ne pas remplacer un effectif manquant par zéro.
- **C.9 et sorties :** distinguer cotisants déclarés, estimation Trésor et total « y compris estimation ». Avant l’export Word, rapprocher une dernière fois le tableau de bord, les annexes, le classeur graphique de référence et le chapitre 5, y compris l’affichage des taux positifs inférieurs à 0,05 %.

Les contrôles chiffrés de départ sont conservés dans le [rapport d’audit ODD](../10_output/audit_odd_2026-11-19/rapport_audit_odd.md) ; il décrit l’état antérieur aux arbitrages ci-dessus.

### Notes de lecture et vérifications déplacées (19 novembre 2026)

- **Maternité — naissances 2020.** Le canevas INS donne 719 335 naissances enregistrées ; la méthode démographique commune donne 4 050 778 naissances estimées (95 989 998 habitants × 42,2 ‰). La couverture géographique et l’exhaustivité des enregistrements restent à préciser auprès de l’INS. Ces deux chiffres ne mesurent pas nécessairement la même chose. Conserver la déclaration originale pour vérification, sans l’utiliser dans le dénominateur ODD.

- **Indice de Gini (chapitre 1).** La valeur publiée de 0,381 provient de l’INS (ECVM 2024, canevas transmis en 2026). La valeur WDI de 0,447 porte sur 2020. L’écart ne permet pas, à lui seul, de mesurer une évolution à méthode constante. Le bulletin conserve cette réserve de comparabilité, sans y répéter le circuit de transmission.
- **Stratégie nationale de protection sociale (chapitre 2).** Pour les références à la stratégie de 2016, la pièce conservée est une fiche contenant des extraits, et non le texte intégral. Pour vérifier le contexte d'une citation, demander la version intégrale au ministère.
- **Unité du seuil de pauvreté (annexe A.3).** Le canevas mentionne « CDF/personne/mois » pour 2 414 et 5 680 CDF, mais son commentaire précise qu’il s’agit de montants journaliers. La source primaire du premier seuil reste à obtenir ; le seuil 2019–2023 demeure provisoire. Pour 2024, l’ECVM fournit un montant annuel de 2 073 282 CDF : c’est cette valeur publiée, et non le montant journalier arrondi de 5 680 CDF, qui sert à la conversion mensuelle.
- **Programmes d’assistance (tableau 3.4).** Les sources du PAM ne confirment pas toutes les mêmes périodes : distinguer la page institutionnelle décrivant les activités et le relevé historique des transferts sans conditions 2021–2022. Pour Cash + Nutrition de l’UNICEF, le résultat de 2021 concerne le Tanganyika ; le périmètre ultérieur et la situation fin 2025 restent à documenter. Ne pas extrapoler à l’ensemble du pays.

### Annexe d’accompagnement — rapprochement du chapitre 4 et des annexes B et C (19 novembre 2026)

**Couverture globale en 2022 — référence nationale harmonisée.** Le 19 novembre 2026, la mention obsolète de 4,6 % a été remplacée dans les tableaux 5.3 et 5.4 par le taux national de 2,2 % des tableaux 5.2 et C.1. L’ancien rapprochement 2,0 % / 2,2 % consigné ci-dessous concerne une autre référence : ne publier une estimation internationale distincte qu’avec sa source et son périmètre.

**Autres vérifications issues des notes retirées :**

- **Pensions et emploi public :** confirmer la nature individuelle des minima CNSSAP de 2023–2024 et la ventilation par sexe en 2025 ; rapprocher le périmètre ILOSTAT 2020 de celui des agents rémunérés en 2024 avant d’interpréter l’évolution du résiduel hors CNSSAP.
- **Maternité et risques professionnels :** vérifier si les faibles effectifs de maternité déclarés correspondent au champ couvert ou à des déclarations incomplètes ; retrouver une source primaire pour les taux de natalité et vérifier le champ du dénominateur AT/MP selon l’année.
- **Allocations familiales :** voir le point A1 sur la répétition de l’effectif CNSS en 2021 et 2023.
- **Alimentation scolaire du PAM, 2024 — vérification du 19 novembre :** conserver les **272 000 enfants de l’ESS** (`ESS_PAM_2024.xlsm`, « Régime 1 », L6). Le [rapport annuel du PAM](../06_sources/officielles_web/WFP_RDC_rapport_annuel_2024.pdf), p. 16, donne ce chiffre arrondi pour six provinces. À la p. 104, activité 04, indicateur A.1.3, colonne « Actual », les lignes des élèves du primaire distinguent **194 636** bénéficiaires sur site et **77 335** pour les rations à emporter, soit **271 971** au total, arrondis à **272 000**. Les lignes du personnel d’appui ne sont pas incluses. L’écart apparent est expliqué à l’arrondi près par la modalité de distribution ; ce tableau n’établit pas à lui seul l’absence de chevauchement individuel.

Cette note de validation est distincte du bulletin publié. Les tableaux conservent leurs sources et leur périmètre ; les arbitrages ci-dessous ne constituent pas des corrections institutionnellement validées.

**Règle commune — écarts entre les ESS et l’annuaire de la CNSSAP.** Les ESS sont la source des données institutionnelles du bulletin ; l’annuaire sert au rapprochement. Conserver la déclaration ESS, sans la remplacer ni la compléter automatiquement par l’annuaire. Une case ESS non renseignée n’est pas un zéro. Les différences de montant, de date d’arrêté, de population ou de rubrique sont regroupées ici pour une demande de clarification à la CNSSAP, sans nouvel arbitrage éditorial pour chaque occurrence. Une correction des données ou un changement de définition doit être documenté séparément.

Pièces : [formulaires ESS de la CNSSAP](../06_sources/ESS/ESS_CNSSAP/), [annuaire statistique CNSSAP 2025](<../13-atelier_validation/Entrant de l'atelier de validation/Fichiers/ANNUAIRE STATISTIQUE CNSSAP_2025.xlsx>) et [note de rapprochement de l’atelier](../13-atelier_validation/notes_comparaison_CNSSAP_ESS_annuaire_2025.txt). La proposition provisoire de cette dernière de privilégier certaines séries de l’annuaire n’est pas la règle retenue pour le bulletin.

| Point | Écart documenté | Vérification à obtenir |
|---|---|---|
| CNSSAP — cotisants du régime de base, 2023 (4.3, B.2, C.9) | 1 004 106 dans l’ESS contre 1 003 277 dans l’annuaire, soit 829 cotisants de plus dans l’ESS. | Décision du 19 novembre : conserver les 1 004 106 cotisants déclarés dans l’ESS. Demander à la CNSSAP si les deux effectifs ont été arrêtés à la même date et couvrent les mêmes catégories d’agents. Examiner cet écart indépendamment de celui de 2025. |
| CNSSAP — cotisants du régime de base, 2025 (4.3, B.2, C.9) | 1 470 429 dans l’ESS contre 1 021 676 dans l’annuaire (+448 753). | Décision du 19 novembre : conserver les 1 470 429 cotisants du régime de base déclarés dans l’ESS. Demander à la CNSSAP de préciser la date d’arrêté et les catégories d’agents incluses dans chaque source, notamment le traitement des enseignants dans la feuille « Cotisants branche des pensions » de l’annuaire. |
| CNSSAP — retraites 2024 (4.1, B.2, C.7) | Régime de base : 10 485 retraités dans l’ESS, contre 9 015 dans l’annuaire, soit un écart de 1 470. | Décision du 19 novembre : conserver les 10 485 retraités déclarés dans l’ESS pour le bulletin et le calcul de C.7. Demander à la CNSSAP la date d’arrêté et le périmètre de chacun des deux décomptes afin d’expliquer l’écart. |
| CNSSAP — retraites 2025 (4.1, B.2, C.7) | Les deux sources totalisent 13 174 retraites : base/basculement = 9 136/4 038 dans l’ESS, 10 613/2 561 dans l’annuaire. | Décision du 19 novembre : conserver la répartition ESS. Demander à la CNSSAP de préciser la règle de classement de chaque source et d’expliquer l’écart de 1 477 entre les effectifs du régime de base. Cet écart ne démontre pas un transfert individuel. |
| CNSSAP — survivants du régime de transfèrement, 2023 (4.12, B.2, C.1) | L’ESS déclare 8 922 conjoints survivants et 8 922 orphelins, soit 17 844 par addition des deux rubriques. L’annuaire indique 9 460 survivants pour ce régime. | Décision du 19 novembre : conserver les deux effectifs ESS. Demander à la CNSSAP de confirmer chaque rubrique et de préciser le périmètre du total de l’annuaire. L’égalité des deux effectifs ne suffit pas à établir un doublon. |
| CNSSAP — survivants du régime de transfèrement, 2022 (4.12, B.2, C.1) | L’ESS déclare 6 044 conjoints survivants et 549 orphelins, soit 6 593 au total, contre 6 177 dans l’annuaire. | Décision du 19 novembre : conserver les effectifs ESS. Demander à la CNSSAP la ventilation des 6 177 par catégorie, à la même date d’arrêté. En attendant, ne pas imputer l’écart de 416 aux conjoints ou aux orphelins. |
| CNSSAP — survivants du régime de transfèrement, 2024 (4.12, B.2, C.1) | L’ESS déclare 7 508 conjoints survivants et 720 orphelins, soit 8 228. Les rubriques détaillées de l’annuaire totalisent également 8 228, mais l’annuaire affiche un total de 8 285. | Décision du 19 novembre : conserver les 8 228 de l’ESS. Demander à la CNSSAP si l’écart de 57 correspond à une catégorie non détaillée ou si le total affiché dans l’annuaire doit être rectifié. |
| CNSSAP — survivants du régime de transfèrement, 2025 (4.12, B.2, C.1) | L’ESS déclare 4 383 conjoints survivants et 550 orphelins, soit 4 933 au total. L’annuaire affiche aussi 4 933, mais ses deux lignes détaillées donnent 2 561 et 4 933, soit 7 494 si on les additionne. | Décision du 19 novembre : conserver la répartition ESS. Demander à la CNSSAP ce que représente chaque ligne de l’annuaire et si les deux lignes sont additives (« Beneficiaires Basc », « Ayant droit retr Basc »). Les 550 orphelins sont déjà compris dans le total ESS. |
| CNSSAP — survivants du régime de base, 2023 et 2024 (4.12, B.2, C.1) | En 2023, l’ESS indique 738 conjoints et 738 orphelins ; en 2024, 2 378 et 2 378. Il s’agit d’une égalité entre rubriques ESS, pas d’un écart chiffré établi avec l’annuaire. | Conserver ces déclarations et demander la confirmation des quatre effectifs ; ne pas déduire un doublon de leur seule égalité. |
| CNSSAP — cotisants aux risques professionnels, 2025 | Cotisants non renseignés dans l’ESS pour cette branche ; l’annuaire utilise 1 021 676, soit le même effectif que pour la branche des pensions. | Demander si les deux branches couvrent les mêmes cotisants. Ne pas importer cet effectif comme une déclaration ESS de la branche. |
| CNSSAP — recettes et cotisations, 2025 (milliards de CDF) | Complémentaire : 262 419 cotisants dans les deux sources, mais 67,750 de recettes ESS contre 66,068418725 de cotisations dans l’annuaire. Risques professionnels : 58,420 contre 39,727023979. Le total ESS des quatre composantes (833,060) correspond aux « produits techniques » de l’annuaire. | Demander quels produits, outre les cotisations, sont compris dans les recettes de chaque branche. La concordance du total n’établit pas l’équivalence des postes. |
| CNSSAP — dépenses et prestations servies, 2025 (milliards de CDF) | 106,730 dans l’ESS au régime de base, contre 35,511682898 dans l’onglet « Prestations servies » de l’annuaire. Les dépenses ESS de base, des risques professionnels et du basculement totalisent 140, soit le montant des « charges techniques » de l’annuaire. | Demander la correspondance entre prestations payées et charges techniques par branche, ainsi que l’unité de chaque feuille. Ne pas interpréter la différence comme un montant de prestations impayées. |
| ODD — couverture globale 2022 | Tableau 4.20 et C.1 : 2 262 834 / 102 396 968, soit 2,2 %. Tableau 4.21 : 2,0 %. Retrancher les 222 800 élèves reproduit l’arrondi de 2,0 %, sans établir comment il a été obtenu. | Retrouver la source et le périmètre exacts du comparatif avant de conclure. |
| ODD — orphelins 2025 | ESS CNSSAP : 448 orphelins du régime de base et 550 du régime de transfèrement (régime 4, L7). | Arbitrage du 19 novembre : les deux groupes sont distincts. Retenir 998 orphelins dans C.2 et reprendre cette composante une seule fois dans C.8. Ne pas ajouter les 550 une seconde fois dans C.1, où ils figurent déjà. |
| ODD global — cotisants CNSSAP 2025 | Les deux sources concordent sur les 262 419 cotisants du complémentaire. Leur inclusion dans l’ODD est une question de méthode, non un écart ESS–annuaire. | Décision du 19 novembre : garder cet effectif dans la fiche de la caisse, mais ne pas l’ajouter aux cotisants du régime de base dans les ODD. |
| Graphiques CNSSAP — figures B.2.1 et B.2.2 | Les figures livrées ne couvrent pas les rubriques R3 et R4 de 2025. Le complémentaire passe de R4 à R2 ; le basculement passe de R2 à R4. | Raccorder les séries par régime, non par numéro de feuille, avant de présenter une évolution tous régimes. |
| Comptes — tableau 4.16 | L’inclusion des dépenses de la quatrième branche dans le montant commun des trois premières branches CNSS reste indéterminée. En 2023–2024, les montants ESS de la CNSSAP ne coïncident pas avec les postes comptables de l’annuaire. | Confirmer le périmètre des charges et les unités ; ne pas ajouter les postes par hypothèse. |

Relecture croisée : fichiers sources Markdown, base `06_donnees/protection_sociale_rdc.db` (ESS),
prévisualisation navigateur, tableau de bord, et vérification Internet sur sources officielles
(NORMLEX, ILOSTAT, FMI DataMapper, Banque mondiale PIP/WDI, ONU WPP/WUP, WSPR 2024-26).

Chaque point indique : localisation, constat, éléments de vérification, gravité, options d'arbitrage.

---

## Note de suivi — Observations techniques retirées de la version publique (2026-11-11)

Les observations ci-dessous sont maintenues dans ce registre de travail ; elles ne figurent plus dans le bulletin destiné à la publication.

- Les ruptures de séries et les réserves de comparabilité relatives aux effectifs CNSSAP 2023–2024 sont documentées au point A4.
- La stabilité des effectifs SESOPA sur la période 2019–2025 est documentée au point A6.
- Les valeurs identiques des enfants couverts par la CNSS en 2021 et 2023 sont documentées au point A1.
- **CNSS — risques professionnels, ESS 2024 (décision du 19 novembre).** Conserver dans la fiche CNSS le total déclaré pour la branche. La somme des effectifs par prestation dépasse ce total de 2 853. Demander à la CNSS quelles prestations entrent dans le total et si une personne recevant plusieurs prestations y est comptée une seule fois. Ne pas attribuer l’écart à des doubles comptes sans confirmation. Cette décision ne modifie pas le calcul de C.5.
- Les contrôles relatifs aux agrégats financiers CNSSAP relèvent du suivi technique des données et ne font pas l'objet d'une note dans le bulletin.
- Les écarts de définition entre les séries et les choix de périmètre restent consignés dans les décisions méthodologiques et les sources de calcul, sans renvoi dans la version publique.

---

## Note de suivi — Reprise de la relecture PROC-003 (2026-11-11)

La revue des sections 4.2 à 4.9 du chapitre 4 et des annexes B et C a été reprise après interruption. Aucun texte du bulletin n'a été modifié dans le cadre de cette passe : conformément à PROC-003, les corrections ci-dessous restent soumises à confirmation avant intervention dans les sections rédigées.

### Constats à traiter après confirmation

1. **Traçabilité des séries pluriannuelles.** Plusieurs tableaux des sections 4.2 à 4.8 et des annexes B et C renvoient à une seule ESS, souvent CNSS 2022, alors que les valeurs couvrent plusieurs institutions et années. Les sources annuelles pertinentes, leurs annotations de validation et les sources des dénominateurs doivent être ajoutées.
2. **CNSSAP, famille et invalidité.** La valeur `0` de la branche familiale CNSSAP en 2022 doit être requalifiée en `N/A`, la branche n'étant pas opérationnelle. La série CNSS 2021/2023 identique doit conserver une réserve explicite ; les périodicités et sources des montants familiaux et des seuils de pauvreté doivent être vérifiées.
3. **Cohérence méthodologique PAM/TRESOR.** `decisions_methodologiques.md` exclut les repas scolaires PAM de l'ODD 1.3.1 strict, tandis que `indicateurs_odd_regles_calcul.md` les retient pour le sous-indicateur national 2.8 des personnes vulnérables. Cette distinction doit être rendue explicite dans les sorties. De même, le libellé de l'indicateur 2.9 doit refléter l'hypothèse TRESOR admise pour cet indicateur complémentaire, sans l'assimiler à une donnée administrative contributive directe.
4. **Annexes.** L'Annexe B contient un bloc résiduel SESOPA/TRESOR non structuré, en doublon des fiches générées, et ses titres de paragraphe ne portent pas systématiquement les badges de validation requis. Les tableaux de l'Annexe C nécessitent des captions et références interactives plus précises.
5. **Points de fond à vérifier auprès des institutions.** Restent notamment à confirmer : la série CNSS des frais funéraires, les données FSS (unités, périmètres et coûts), les données des mutuelles CGAT 2024-2025, les sources primaires des seuils de pauvreté et les données CNSSAP 2025.

### Contrôles effectués

- Les NOTE_INTERNE, la numérotation et les badges déjà présents dans les sections du chapitre 4 ont été préservés.
- Les exclusions des indemnités journalières de maladie et de maternité, ainsi que l'exclusion de la santé de l'ODD 1.3.1, sont correctement appliquées.
- La valeur OIT 2022 est séparée du calcul national dans la section 4.9.
- `py -3 -m unittest discover -s 09_scripts -p "test_*.py" -v` : 40 tests réussis.
- `git diff --check` : aucune erreur d'espacement.

---

## A. Données à confirmer auprès des institutions

### A1. CNSS — enfants couverts identiques en 2021 et 2023 (Tableau 4.6)
- **Statut : réserve ajoutée (2026-11-10).** La valeur est conservée, mais une note de prudence signale la duplication apparente et demande confirmation à la CNSS.
- **Fichier :** `03_chapitres/chapitre_4/4.4_enfants_familles.md`, Tableau 4.6 ; repris en Annexe C (C.1, ligne allocations familiales).
- **Constat :** 2021 = 2023 = 1 256 585 enfants, valeur strictement identique.
- **Vérification :** la base ESS (`prestations_historique`) contient bien 1 256 584,83 enfants estimés pour chacune des deux années. La transcription est fidèle ; l’égalité des valeurs ne suffit pas à établir une reconduction.
- **Gravité :** critique (indicateur enfants ODD 1.3.1 affecté).
- **Décision du 19 novembre 2026 :** conserver les effectifs déclarés dans les calculs. Demander à la CNSS si l’effectif des allocataires de 2023 a été établi à partir des registres de cet exercice ou repris de 2021. Dans l’attente, ne pas interpréter l’égalité des estimations comme une stabilité démontrée.

### A2. CNSS — allocation des frais funéraires : série erratique et incohérence 4.12/4.13
- **Statut : vérifié et requalifié (2026-11-10).** Le fichier ESS CNSS 2024 ne contient qu'une seule prestation funéraire, « allocation des frais funéraires », avec un montant unitaire de 320 000 CDF ; cette ligne est également la seule retrouvée dans l'import `source_id=228`. Le montant de 230 000 CDF concerne des pensions et non une seconde prestation funéraire.
- **Fichier :** `03_chapitres/chapitre_4/4.6_deces_survie.md`, Tableaux 4.12 et 4.13.
- **Constat restant :** la série historique des montants unitaires doit toujours être confirmée auprès de la CNSS ; la réserve ne repose toutefois plus sur une prétendue seconde ligne funéraire en 2024.
- **Vérification :** le classeur source et la base ESS concordent sur l'unique ligne funéraire 2024 ; aucune fusion ni correction de donnée n'est effectuée.
- **Gravité :** majeur.
- **Arbitrage proposé :** demander à la CNSS la distinction entre les deux prestations funéraires et la validation des montants ; harmoniser ensuite T4.12/T4.13.

### A3. CNSS — indemnité journalière de maternité : 2, 2, 17, 2, 71 bénéficiaires (2020–2024)
- **Statut : vérifié et réservé (2026-11-10).** Les valeurs du tableau concordent avec les imports ESS CNSS 2020–2024 : 2, 2, 17, 2 et 71 bénéficiaires. Aucune correction de donnée n'est justifiée sans confirmation de la CNSS.
- **Fichier :** `03_chapitres/chapitre_4/4.3_age_actif.md`, Tableau 4.4 ; Annexe C.
- **Constat :** effectifs implausiblement faibles au regard des cotisantes CNSS. Le texte signale déjà la fragilité.
- **Gravité :** majeur.
- **Arbitrage proposé :** vérification auprès de la CNSS (taux de recours, exhaustivité de la déclaration ESS). Conserver la mention de prudence existante.

### A4. CNSSAP — rupture 2022→2023 des cotisants (198 399 → 1 004 106) — DM-019
- **Statut : arbitrage acté avec réserve (2026-11-10).** Les effectifs 2023–2024 sont traités comme des cotisants actifs N4 et réintégrés de manière homogène dans le Tableau 4.3, le tableau de bord et les annexes. La rupture de série et la répétition de l'effectif dans les prestations restent signalées comme réserves de comparabilité.
- **Fichiers :** chapitre 4 (Tableau 4.3, [N/D] appliqué), Annexe B (B.2.3/B.2.5), Annexe C (C.1 : la ligne « Régime de base (CNSSAP, cotisants) » affiche 1 004 106 en 2023 et 1 013 104 en 2024).
- **Constat résolu :** le chapitre 4, l'Annexe C et le tableau de bord appliquent désormais le même traitement N4.
- **Gravité :** critique (cohérence inter-chapitres et niveau de l'indicateur global).
- **Arbitrage appliqué :** retenir N4 dans l'ensemble des sorties, avec réserve explicite sur la rupture 2022–2023.

### A5. CNSSAP — périmètre des agrégats financiers 2023–2024 (Tableaux 4.16 et 4.17)
- **Statut : vérifié et traité (2026-11-10).** Les agrégats et ratios concordent avec la somme des composantes ESS disponibles ; la réserve sur les doublons potentiels est maintenue.
- **Fichier :** `03_chapitres/chapitre_4/4.8_depenses_financement.md`.
- **Constat corrigé :** les valeurs ont été recalculées sur l'ensemble des composantes déclarées dans les ESS (recettes 2023 : 353,8 Mds ; 2024 : 569,2 Mds ; prestations 2023 : 32,8 Mds ; 2024 : 51,3 Mds).
- **Vérification :** table `indicateurs_regime` (source ESS CNSSAP 2023/2024).
- **Gravité :** majeur.
- **Traitement :** la somme des composantes est retenue pour 2023–2025, avec réserve sur l'absence éventuelle de doublons. Les ratios d'efficience sont recalculés sur ce même périmètre : 56,0 % en 2023 et 58,9 % en 2024.

### A6. SESOPA — effectifs strictement identiques 2019–2026, y compris année non écoulée (2026)
- **Statut : traitement éditorial arbitré (2026-11-10).** Le bulletin reste limité à 2019–2025 ; les données SESOPA 2026, disponibles pour janvier–juillet seulement, sont conservées dans l'ESS et la base mais ne figurent pas dans les tableaux ni les graphiques. Elles pourront être mentionnées uniquement dans le texte.
- **Fichiers :** `03_chapitres/chapitre_4/4.6_deces_survie.md` (T4.12), Annexe B (B.6.3/B.6.7), Annexe C (C.1).
- **Constat :** 2 315 cotisants / 964+277+718 bénéficiaires reconduits chaque année, y compris 2026. DM-020 documente déjà l'anomalie.
- **Gravité :** majeur.
- **Traitement retenu :** ne pas afficher de colonne 2026 dans les tableaux du bulletin ; conserver la donnée ESS 2026 comme information documentaire, avec mention explicite de la couverture janvier–juillet uniquement dans le texte si nécessaire.

### A7. TRESOR (hypothèse de cotisants actifs hors CNSSAP) — série révisée
- **Statut : arbitré (2026-11-11).** Les effectifs TRESOR sont retenus dans le sous-indicateur des cotisants actifs à la retraite (2.9), mais restent exclus de l'indicateur global ODD 1.3.1. Ils sont estimés par différence, sans double compte avec la CNSSAP.
- **Fichier :** Annexe B (B.7.2), Annexe C (C.1, ligne « Pensions de retraite octroyé de la fonction publique »).
- **Constat :** en l'absence de total public homogène pour 2023, le calcul reprend l'observation ILOSTAT 2020 (1 622 972) et donne 618 866 après soustraction des 1 004 106 cotisants CNSSAP. En 2024, le total de 1 727 000 agents rémunérés, rapporté par Radio Okapi à partir de « La Fonction publique en chiffres », donne 713 896.
- **Gravité :** majeur.
- **Réserve maintenue :** les totaux de référence 2019–2024 ne constituent pas encore une série administrative homogène. Le rapport gouvernemental primaire et une ventilation institutionnelle des agents publics restent à obtenir.

### A8. FSS — « Population cible (ville-province de Kinshasa) : 1618 millions » (Tableau B.5.3)
- **Statut : traité avec intégration des données de l'atelier (2026-11-11).** La valeur manifestement erronée est retirée. Les données institutionnelles FSS 2023–2025 sont désormais présentées comme une source distincte de l'ESS, sous l'intitulé original « Kobota Ofele (non contributif) », avec distinction entre le programme quantifié et les programmes non renseignés ou non opérationnels.
- **Fichier :** `04_annexes/annexe_B_fiches_institutionnelles.md`, ligne « Population cible ».
- **Constat initial :** valeur manifestement mal saisie. Aucune source dans le dépôt ne permet de trancher entre « 16–18 millions » (fourchette FSS) et une autre valeur. Référence externe : ONU WUP donne ≈ 17,0 M d'habitants pour l'agglomération de Kinshasa en 2024.
- **Gravité :** critique (valeur absurde en l'état) — corrigée en [N/D], valeur définitive à confirmer.
- **Réserve maintenue :** les totaux additionnent femmes enceintes et nouveau-nés et les périmètres varient selon l'année ; ils ne sont pas assimilés à des personnes uniques ni intégrés aux agrégats ESS.

---

## B. Choix méthodologiques à trancher

### B1. ODD 1.3.1 — écart entre la valeur calculée (≈ 4,6 % en 2022) et la valeur publiée par l'OIT (5,2 % en 2022)
- **Statut : traité et acté (2026-11-11).** La source ILOSTAT est archivée ; le paragraphe comparatif et la ligne « RDC (valeur publiée par l'OIT) » sont présents. Le calcul national reste la valeur principale et la valeur OIT (5,2 % en 2022) est présentée séparément, conformément à DM-023.
- **Fichiers :** `03_chapitres/chapitre_4/4.9_odd_131.md`, Annexe C.
- **Vérification Internet :** ILOSTAT (`SDG_0131_SEX_SOC_RT_A`, ref_area=COD) publie **5,2 %** pour 2022 (source XA:6472) ; détail par branche : pension 1,0 ; AT 1,8 ; enfants 2,5 ; etc. — https://rplumber.ilo.org/data/indicator/?id=SDG_0131_SEX_SOC_RT_A&ref_area=COD&format=.csv
- **Constat :** le bulletin calcule à partir des ESS nationales (option documentée dans `indicateurs_odd_regles_calcul.md`) ; l'OIT publie une estimation différente. Aucune des deux n'est « fausse », mais l'écart doit être explicité.
- **Gravité :** majeur (comparabilité internationale).
- **Traitement retenu :** conserver le calcul national et présenter la valeur OIT séparément, sans les additionner ni les substituer l'une à l'autre.

### B2. Seuil de pauvreté : 72 420 CDF/mois (2019–2023, provisoire) puis environ 172 774 CDF/mois (2024)
- **Statut : traité avec réserve (2026-11-11).** Le seuil ECVM 2024 de 5 680 CDF/jour est corroboré par les résultats publics ; le montant mensuel retenu est dérivé du seuil annuel publié (2 073 282 CDF / 12). La valeur 2 414 CDF/jour pour 2019–2023 n'a pas été retrouvée dans une publication publique vérifiable et reste provisoire.
- **Fichiers :** Tableaux 4.2, 4.7, 4.10 ; Annexe A.3.
- **Constat :** saut de +135 % non commenté dans les notes de tableau. Vraisemblablement passage de l'Enquête 1-2-3 à l'ECVM 2024 (INS), mais non documenté explicitement à côté des valeurs.
- **Gravité :** majeur (le ratio pension/seuil change de base en 2024).
- **Traitement retenu :** conserver les deux périodes avec une note de rupture méthodologique ; ne pas présenter 2 414 CDF/jour comme une valeur INS définitivement confirmée.

- **Harmonisation (2026-11-19), tableaux 4.2, 4.7, 4.10 et 4.13 :** afficher la référence provisoire de 72 420 CDF/mois reconduite de 2019 à 2023, le seuil ECVM de 172 774 CDF/mois en 2024 et N/D en 2025, sans ligne de pourcentage. Il ne s’agit pas de cinq observations INS indépendantes. Demander à l’INS la publication primaire, l’unité et les années de validité des 2 414 CDF/jour.

### B2 bis. CNSS — rupture du minimum mensuel de pension payé en 2023
- **Constat vérifié :** ESS CNSS, feuille « Régime 3 », ligne « Pension de retraite » : la cellule Q5 (minimum mensuel payé) passe de 320 000 CDF en 2022 à 230 000 CDF en 2023 et 2024. R5 (moyenne) n’est pas renseignée.
- **Question à la CNSS :** confirmer la comparabilité des montants et préciser l’origine de la baisse déclarée. Dans l’intervalle, conserver la série telle que déclarée, sans en déduire une baisse du minimum légal ou des pensions individuelles.

### B3. Sous-indicateur « Enfants » : dénominateur INS 0–17 ans

**Point connexe — tableau 4.7, barème des allocations familiales CNSS (2019–2025).** Les articles 3 et 4 de l’[arrêté ministériel n° 137](https://annuairetravail-rdc.cd/detail?slug=arrete-ministeriel-n-137-determinant-le-montant-les-modalites-de-paiement-des-allocations-familiales-et-les-conditions-de-suspension) fixent 8 100 CDF par enfant et par mois, payables à terme échu chaque trimestre (24 300 CDF pour trois mois de droits). La reproduction consultée est signalée « modifié » sans préciser si le montant a changé. Demander à la CNSS les dates d’application de ce barème et des éventuelles revalorisations. Ne pas reconduire la valeur sur sept années sans cette chronologie ; distinguer barème et montant effectivement payé.
- **Statut : traité (2026-11-11, arbitrage révisé).** Le dénominateur INS/RDC A3 est prioritaire pour le sous-indicateur : population âgée de 0 à 17 ans. Les effectifs 2019–2024 sont dérivés des proportions A3 arrondies et de la population totale INS ; cette précision est conservée dans les métadonnées et les notes méthodologiques.
- **Fichiers :** `4.9_odd_131.md`, `00_pilotage/indicateurs_odd_regles_calcul.md`, `10_output/dashboard_settings.json`.
- **Gravité :** majeur (le taux dépend directement du dénominateur retenu).
- **Arbitrage retenu :** utiliser le dénominateur INS A3 0–17 ans et documenter le choix dans DM-024.

### B4. Cantines scolaires PAM — « décision a été prise d'intégrer » non documentée

**Rupture de série 2024–2025 — tableau 4.8.** Le [rapport PAM 2024](../06_sources/officielles_web/WFP_RDC_rapport_annuel_2024_metadata.txt) cite 272 000 enfants dans le texte et 194 636 enfants servis sur site dans le tableau détaillé, pour une activité couvrant six provinces. Le [rapport PAM 2025](../06_sources/officielles_web/WFP_RDC_rapport_annuel_2025_metadata.txt) dénombre 145 030 élèves du primaire servis en repas chauds sur site dans cinq provinces, hors personnel d’appui et rations à emporter. Le niveau scolaire et le territoire ne sont pas établis à périmètre constant. **Décision :** conserver 145 030 comme donnée source, afficher **[N/D]** en 2025 dans le tableau 4.8 et ne pas calculer de variation 2024–2025. N/D désigne ici l’absence d’effectif comparable, non l’absence de repas servis. Cette décision de présentation ne modifie pas les calculs ODD.
- **Statut : traité (2026-09-03).** Phrase reformulée dans la note du Tableau 2.4 : le programme est présenté dans la cartographie de la protection sociale des enfants mais demeure exclu de l'ODD 1.3.1 (prestation en nature), avec renvoi explicite à FICHE-002 et DM-011 — conforme au registre d'inclusion.
- **Fichier :** `03_chapitres/chapitre_2/2_1_cartographie_tableaux.md` (note du Tableau 2.4) vs `00_pilotage/registre_inclusion_programmes.md` (FICHE-002 : exclu de ODD 1.3.1, prestation en nature).
- **Gravité :** majeur (contradiction apparente entre cartographie et registre).
- **Arbitrage proposé :** soit référencer une décision méthodologique explicite (nouvelle DM), soit reformuler la note pour préciser que l'intégration vaut pour la cartographie (protection sociale des enfants au sens large) et non pour l'indicateur ODD 1.3.1.

### B5. MINAS présent dans le Tableau 2.4 (transferts) et le Tableau 2.5 (services — niveau 3)
- **Statut : vérifié (2026-11-10).** La version actuelle du Tableau 2.4 ne contient pas de programme MINAS de transferts ; le MINAS n'apparaît que dans le Tableau 2.5, pour les centres de promotion sociale et d'apprentissage professionnel. Le risque de double lecture n'est donc pas constaté dans la version actuelle.
- **Fichier :** `2_1_cartographie_tableaux.md`.
- **Gravité :** mineur à majeur (risque de double lecture).
- **Traitement :** aucune modification supplémentaire nécessaire ; conserver la distinction actuelle entre assistance sociale et politique sectorielle de niveau 3.

### B5 bis. Mutuelles volontaires (POMUCO/CGAT) — séries manquantes
- **Statut : traité (2026-11-10).** Les formulaires ESS CGAT 2024 et 2025 et la présentation institutionnelle POMUCO/CGAT ont été extraits des entrants, classés et intégrés. La série ESS distingue Kinshasa, le Kongo-Central et Goma sur 2021–2025 ; les années 2019–2020 restent [N/D]. Ces régimes volontaires ne sont pas inclus dans les indicateurs de couverture.
- **Fichier :** `04_annexes/annexe_B_fiches_institutionnelles.md`, section B.8.
- **Traitement :** les effectifs 2024–2025 sont ajoutés sans extrapolation. Les montants financiers libellés en dollars sont conservés comme données de source mais ne sont pas convertis en CDF sans taux documenté.

### B6. Terminologie « régimes octroyés » / « dispositif statutaire budgétaire »
- **Statut : traité (2026-09-03).** Entrée « Régime octroyé » ajoutée au glossaire (`05_references/glossaire.md`), rattachée explicitement à la catégorie « dispositif statutaire budgétaire », avec règle d'usage (conserver l'intitulé exact des sources).
- **Fichiers :** `4.2_vieillesse.md`, `4.3_age_actif.md`, Annexe C (« Pensions de retraite octroyé de la fonction publique »).
- **Constat :** « régime octroyé » n'est pas défini dans `05_references/glossaire.md` (qui définit « dispositif statutaire budgétaire »). Accord grammatical également à revoir (« retraite octroyé »).
- **Gravité :** mineur.
- **Arbitrage proposé :** ajouter une entrée au glossaire ou unifier vers « dispositif statutaire budgétaire ».

### B7. Millésime FMI WEO à préciser
- **Statut : clôturé (2026-11-11).** Les valeurs sont attribuées explicitement au FMI, WEO/DataMapper, millésime 2026 dans la citation de la source ; la mention erronée de la Banque mondiale WDI dans le résumé de section a été corrigée. Le millésime 2026 est conservé, car les données correspondent à la série DataMapper courante consultée le 15 juillet 2026.
- **Fichier :** `02_introduction_generale/0_2_contexte_economique_emploi.md` ; source `06_sources/officielles_web/FMI_WEO_RDC_croissance_pib_pib_habitant_2024.txt`.
- **Vérification Internet :** les valeurs (+6,4 ; +9,3 ; +8,5 ; +6,1) correspondent exactement au DataMapper FMI **courant** (édition 2025/2026), pas au WEO d'octobre 2024 (qui donnait 5,9 ; 8,8 ; 8,4 ; 4,7).
- **Gravité :** mineur (chiffres justes, millésime imprécis).
- **Traitement :** aucune modification supplémentaire nécessaire pour la présente édition.

### B8. Ratification C102 — ajouter la date exacte
- **Statut : clôturé (2026-11-11).** La date exacte est bien indiquée dans `1_2_approche_bit_oit.md` : « ratifiée le 3 avril 1987 » (NORMLEX).
- **Vérification Internet :** NORMLEX confirme : Parties V, VII, IX, X acceptées, en vigueur, ratification du **3 avril 1987**. Le bulletin dit « ratifiée en 1987 » : exact.
- **Traitement :** aucune modification supplémentaire nécessaire pour la présente édition.

---

## C. Sections incomplètes (à signaler, pas à inventer)

| Élément | Fichier | État |
|---|---|---|
| Avant-propos | `01_pages_preliminaires/avant_propos.md` | non rédigé (nécessite signature institutionnelle) |
| Table des matières | `01_pages_preliminaires/table_des_matieres.md` | placeholder |
| Listes tableaux/figures/encadrés | `01_pages_preliminaires/listes_tableaux_figures_encadres.md` | « À compléter » |
| Annexes A1, A2, D, E, F, G | `04_annexes/` | structures initiales, à rédiger |
| Figures FIG_CH4_4.2 à 4.7 | notes internes des sections 4.2–4.8 | prévues, non générées (aucun fichier dans `08_figures/`) |
| Comparaisons régionales ODD 1.3.1 | `4.9_odd_131.md` | traité — Afrique subsaharienne 19,1 % et monde 52,4 % (2023), pays comparables non chiffrés faute de valeur vérifiée |
| Données CNSS 2023–2025 (cotisants, dépenses de prestations) | ch. 4, Annexes B et C | à obtenir auprès de la CNSS |

---

## D. Points vérifiés et confirmés (aucune action)

- Numérotation « dossier chapitre_N / titre Chapitre N+1 » : **documentée et assumée** (note de cohérence de `00_pilotage/architecture_rapport.md`, juin 2026) — les signalements des relecteurs sur ce point sont des faux positifs.
- Références normatives OIT : C102 (1952, 9 branches, ratification RDC 1987 — Parties V, VII, IX, X) et R202 (2012) : **confirmées** (NORMLEX).
- WSPR 2024-26 : 52,4 % monde / 19,1 % Afrique (données 2023) : **confirmés**.
- Gini 0,447 (2020, Banque mondiale PIP) et 0,381 (INS ECVM 2024) : les deux valeurs existent ; la note de bas de page du fichier 0_2 explique déjà l'écart.
- Croissance démographique 3,3 %/an (92,9 M → 109,3 M sur 2019–2024) : **calcul exact** ((109,3/92,9)^(1/5)−1 = 3,3 %).
- Taux d'activité 63,44 % (ILOSTAT/MICS 2020), emploi informel ≈ 96 % (96,3 % en 2020) : **confirmés**.
- Chômage 4,4 % : correspond à l'estimation modélisée ILOEST 2024 (4,421 %), sourcée dans `06_sources/officielles_web/OIT_ILOSTAT_RDC_emploi_secteur_chomage_2021_2024.txt` — cohérent (l'enquête MICS 2020 donne 1,47 %, série différente ; le texte cite bien la définition BIT/estimation OIT).
- Ratio d'efficience CNSSAP 2023 = 56,0 % : **recalculé** après intégration des composantes ESS déclarées.
- Annexe C, numérateur 2025 = 4 274 : cohérent (somme des seules composantes SESOPA disponibles en 2025 : 2 315 + 964 + 277 + 718) ; la note de lecture du tableau et le texte 4.9 expliquent le caractère partiel de 2025.
- Population Kinshasa ≈ 17,1 M (2024) : confirmée (ONU World Urbanization Prospects) — à sourcer « ONU DESA, WUP » et non « WPP » le cas échéant.
