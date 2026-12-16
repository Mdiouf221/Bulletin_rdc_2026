# Audit des indicateurs ODD — bulletin RDC, 19 novembre 2026

## Avis de publication

**L’arithmétique des tableaux ne suffit pas à valider les indicateurs.** La transcription du tableau 5.2 dans le Word concorde avec le Markdown, et chaque taux calculable de l’annexe C est reproductible à une décimale à partir des deux effectifs publiés. Plusieurs résultats ne mesurent cependant pas exactement ce qu’annonce leur libellé. Ne pas traiter ces correspondances comme une validation statistique ou institutionnelle. Aucun chiffre, réglage, formulaire ou fichier de publication n’a été corrigé dans cet audit.

## Ce qui a été vérifié dans la publication

- **63 cas** : neuf séries C.1 à C.9 sur sept années (2019–2025). **50 taux** calculables : 50 concordent après division du numérateur par le dénominateur et arrondi à une décimale. **Six** taux sont N/D en 2025 ; **sept** cas de chômage sont N/A pour absence de régime dans le périmètre. La synthèse 5.2 ne comporte pas de ligne chômage : c’est une omission de présentation, pas un taux nul. Les 56 positions des huit autres séries de 5.2 concordent avec C, y compris les six N/D.
- **Word effectivement livré** : comparaison cellule par cellule des sept colonnes annuelles des huit tableaux numériques C.1–C.9, y compris les lignes de composantes, avec le Markdown. Le tableau 5.2 a également été relu dans le DOCX. La somme des composantes numériques publiées de chaque numérateur disponible concorde à l’unité affichée ; les données manquantes ne sont **pas** pour autant des contributions nulles. Les deux lignes nationales supplémentaires de 5.2 (statutaire budgétaire ; consolidée) ont été contrôlées séparément : 14 cellules N/D.
- **Continuité** : les 24 taux historiques comparables transcrits en C.10 ont été rapprochés des tableaux 14, 15, 16, 17, 18 et 20 du premier bulletin et des quatre années correspondantes dans C.1–C.9. La fidélité de la transcription ne rend pas les champs comparables. Exemple : pour l’AT/MP, le premier bulletin rapporte 616 595 à 35 059 191 en 2022 (1,76 %) ; l’édition actuelle reprend le même numérateur mais utilise 54 679 981 au dénominateur (1,1 %).

## Constats sur les supports et l’interprétation

| Priorité | Constat démontré | Incidence et action proposée |
|---|---|---|
| Haute | **Le classeur des graphiques conserve une autre série globale pour 2021–2025.** Dans l’onglet `C1_global_131`, les cellules B17:D21 ne reproduisent pas les totaux de C.1. En 2022 il affiche 2 040 033,91 / 102 396 968 = 1,9923 %, contre 2 262 834 / 102 396 968 = 2,2 % dans le bulletin. Les écarts de numérateur, à l’unité, sont exactement 226 000, 222 800, 237 000, 272 000 et 145 030 : les repas scolaires comptés dans C.1. | Ce n’est pas une explication du 4,6 % historique. C’est une **deuxième** incohérence, reproductible dans le classeur. La courbe PNG du Word de relecture audité est proche de 2,2 % en 2022 et de 3,0 % en 2023 ; elle n’est pas la série Excel. Les 16 images C de ce Word sont identiques aux PNG archivés. Régénérer et contrôler aussi le classeur **avant** un export Word à graphiques Excel liés ou incorporés. |
| Haute | **La ligne « cotisants à un régime contributif » de 5.2 ne correspond pas à sa définition en 5.1.** En 2024, son numérateur comprend 1 815 905 cotisants déclarés et un résiduel Trésor estimé de 713 896. Le résiduel représente 28,2 % du total. | À dénominateur publié identique, la série déclarée seule donnerait 3,34 %, contre 4,66 % avec le résiduel (4,7 % publié). Il s’agit d’une sensibilité, pas d’une valeur corrigée. Séparer la série administrative, l’hypothèse budgétaire et la couverture dédoublonnée ; ne pas présenter cette dernière comme connue. |
| Haute | **C.1 n’est pas un décompte de personnes distinctes.** Le total national ajoute notamment les repas scolaires et les allocations familiales, sans identifiant individuel commun. En 2025 les 262 419 du complémentaire CNSSAP s’ajoutent aux 1 470 429 du régime de base ; simultanément, les déclarations de la CNSS manquent. | L’erreur potentielle n’est pas à sens unique : données manquantes et doubles comptes peuvent se compenser. Éviter les termes « minimum national » et « baisse de la couverture » ; annoncer le champ et une série à champ constant avant d’interpréter l’évolution. Ne pas retirer les repas scolaires par défaut : isoler le choix national et en documenter la comparabilité. |
| Lecture | **L’arrondi masque des bénéficiaires réels.** C.2 en 2025 : 448 / 59 229 488 × 100 = 0,000756 %, affiché 0,0 %. C.3 a un numérateur nul en 2019 mais positif en 2020–2024 malgré le même affichage. | Conserver l’effectif et préciser « inférieur à 0,05 % » lorsque le taux est positif et s’arrondit à 0,0 %. Ne jamais l’appliquer aux vrais zéros ou aux N/D. |

## Portée de la preuve

**L’écran « Indicateurs » n’est pas identique aux tableaux du bulletin.** Sur 63 triplets (numérateur, dénominateur, taux), 45 concordent à la précision publiée ; 18 diffèrent sur au moins un champ, y compris les différences de statut. Ces 18 cas se répartissent sans double compte :

- **C.8, cinq années (2021–2025)** : l’interface ne reprend pas les repas scolaires dans ce sous-indicateur. En 2025, elle combine 448 personnes et la population totale et donne 0,0 % ; le bulletin retient 145 478 personnes, mais n’a pas de dénominateur établi, donc n’affiche pas de taux.
- **C.6, sept années** : le tableau de bord utilise zéro au numérateur et ne donne pas de taux ; l’annexe dit *non applicable*. Ces deux descriptions ne doivent pas être exportées comme si elles étaient interchangeables.
- **Six autres séries en 2025** : C.2 (dénominateur absent de l’écran, présent en annexe), C.3, C.4, C.5, C.7 et C.9 (zéros ou valeurs manquantes traités différemment). En particulier, l’interface affiche **0,0 % d’invalidité**, alors que l’annexe donne **N/D** faute de numérateur. Un zéro ne doit pas signifier « aucune donnée reçue ».

Les contrôles de publication portent sur le [Word du 19 novembre](../bulletin_relecture_2026-11-19.docx), le [classeur graphique livré](../annexe_C_graphiques_par_indicateur.xlsx), le [chapitre 5](../../03_chapitres/chapitre_5/00_plan_chapitre_5.md) et l’[annexe C](../../04_annexes/annexe_C_detail_indicateurs.md). Les quotients de publication sont recalculés à partir des effectifs affichés ; le contrôle des formulaires et des séries externes est distinct. Une cellule source concordante prouve la transcription, non l’exhaustivité de l’institution ni l’unicité des bénéficiaires. Aucun arbitrage institutionnel n’est présumé.

## Numérateurs : preuve ESS et contrôles institutionnels

Le [classeur de preuves des numérateurs](preuves_numerateurs.xlsx) rapproche **30 classeurs ESS**, lus en valeurs et en formules, des cellules de l’annexe C. Selon les règles nationales documentées, **51 numérateurs chiffrés sur 51 et les 249 valeurs numériques de leurs composantes** se reproduisent à l’unité publiée. Les 12 autres cas sont cinq N/D et sept N/A. C.8 en 2025 explique pourquoi 51 numérateurs numériques ne donnent que 50 taux : son numérateur existe, son dénominateur manque.

**L’annexe B ne suffit pas à valider les totaux de branche.** Pour la CNSS, risques professionnels, le total de branche est correctement retranscrit. Mais la somme des prestations ESS moins le total déclaré vaut **+589** (2020), **+1 210** (2022), **−157** (2023) et **+2 853** (2024). Vérifier auprès de la CNSS si les lignes sont additives ou si les totaux excluent certains postes ; ne pas corriger le total sur la seule foi de la somme.

**Pièces manquantes dans la chaîne examinée :** ESS de la CNSSAP pour 2019, du PAM pour 2019–2020, de la CNSS et du Trésor pour 2025. Les anciennes publications ou les estimations de remplacement ne sont pas des déclarations ESS pour ces années.

## Dénominateurs : reproductibilité et limites

La [matrice des sources et cellules](preuves_denominateurs.csv) retrace les **53 valeurs numériques**, les **3 N/D** (maternité, vieillesse et vulnérables en 2025) et les **7 N/A** de l’annexe. Les résultats se reproduisent selon les hypothèses du projet. Cela ne transforme pas les approximations en mesures observées.

| Série | Problème de mesure | Décision nécessaire |
|---|---|---|
| C.5 AT/MP | 57 916 420 en 2024 (part INS appliquée à la population), contre 39 847 328 en 2025 (force de travail modélisée par l’OIT). Le premier mode de calcul ne démontre pas qu’il compte les actifs occupés ou au chômage au sens du BIT. | Ne pas interpréter la baisse de 18,1 millions comme un mouvement du marché du travail. Tester une série homogène de force de travail et documenter le champ retenu. |
| C.9 cotisants | Pour 2019–2024, approximation INS « 15+ moins 65+ » ; pour 2025, 57 506 566 personnes de 15–64 ans selon WPP. La mention Banque mondiale dans la fiche du classeur ne décrit pas les séries employées. | Distinguer population d’âge actif et population économiquement active ; rectifier la référence de la fiche après arbitrage. |
| C.3 maternité | En 2020, 719 335 naissances enregistrées ; pour 2019 et 2021–2024, population × taux brut de natalité provenant d’une source secondaire. Une naissance n’est pas nécessairement une femme distincte. | Vérifier l’exhaustivité de l’enregistrement de 2020 et la source démographique primaire ; ne pas présenter la série comme homogène. |
| C.4 invalidité | La multiplication de la population par 3 % est reproductible. Elle ne constitue pas une mesure annuelle de la prévalence nationale du handicap sévère. | Maintenir « dénominateur estimé » et confirmer la population que couvre effectivement le numérateur ESS. |
| C.8 assistance | Population moins cotisants et pensionnés : les soustractions sont reproductibles jusqu’en 2024, mais incluent une estimation Trésor ; en 2025 les deux soustractions ne sont pas établies. | En 2025 ne calculer aucun taux avec la population totale par défaut. |

La [revue du tableau de bord](methode_tableau_de_bord.md) distingue calcul effectivement exécuté, règles documentées et calcul de l’export.

## Santé et comparaisons internationales

L’indice ODD **3.8.1** ne se calcule pas avec les cotisants ou les bénéficiaires ESS. Les tableaux 5.5 à 5.7 comportent douze cellules N/D, mais la série révisée de l’OMS donne pour la RDC **41, 40, 39, 40 et 41 points sur 100** en 2015, 2017, 2019, 2021 et 2023. Les valeurs d’observation disponibles ne remplacent pas une cible nationale. L’indicateur de protection financière **3.8.2** n’est pas tabulé dans cette édition ; les chiffres de la première édition et ceux de la définition révisée ne doivent pas être mis bout à bout. La [revue santé et comparaisons](autres_odd_synthese.md) précise les définitions et millésimes. La [matrice complémentaire](autres_odd_matrice.csv) distingue données publiées, observations OMS et références du premier bulletin.
