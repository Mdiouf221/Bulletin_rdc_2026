# Annexe C — Détail des indicateurs de couverture

<!-- NOTE_INTERNE
Objectif de l'annexe :
Présenter individuellement chaque indicateur de couverture ODD 1.3.1 / BIT retenu dans le bulletin (indicateur global et sous-indicateurs par contingence sociale), l'un après l'autre, avec pour chacun : son évolution dans le temps (2019-2025), le détail du calcul de son numérateur (régimes et prestations inclus, par année) et la valeur de son dénominateur. Cette annexe est le pendant statistique, au niveau des indicateurs, de l'Annexe B (pendant institutionnel).

Positionnement éditorial :
Le chapitre 4 présente les indicateurs de couverture agrégés par contingence sociale, dans une lecture narrative. Cette annexe donne la traçabilité complète du calcul de chaque indicateur : quelle valeur est utilisée comme numérateur, quels régimes/prestations y contribuent année par année, et quel dénominateur est retenu. Elle reprend la structure de l'onglet « Indicateurs » du tableau de bord interactif.

Structure par indicateur (inspirée du Tableau 14 du premier bulletin RDC) :
- Encadré méthodologique (définition, numérateur, dénominateur, formule — cadre BIT/OIT)
- Tableau de synthèse unique 2019-2025, mêmes colonnes années sur toutes les lignes :
  - ligne « Indicateur de couverture (%) »
  - ligne « Numérateur (nombre de personnes) », suivie immédiatement de ses lignes de détail « Dont … » en italique (un régime/une prestation par ligne, « — » = non inclus ou absent cette année-là)
  - ligne « Dénominateur (population de référence) », dont le détail de construction par année est renvoyé en note de bas de page plutôt qu'affiché en clair
- Représentation graphique de l'indicateur (%) et du numérateur (nombre) — pas de graphique pour le dénominateur

Indicateurs couverts (ordre du sélecteur du tableau de bord) :
- ODD 1.3.1 — Indicateur global
- 2.2 Enfants ; 2.3 Maternité ; 2.4 Handicap/invalidité ; 2.5 AT/MP ; 2.6 Chômage ;
  2.7 Vieillesse ; 2.8 Vulnérables/assistance ; 2.9 Cotisants actifs retraite

Le sous-indicateur 2.6 (chômage) est non applicable : aucun régime d'assurance chômage n'existe dans le périmètre du bulletin. Le sous-indicateur relatif aux personnes vulnérables est calculé à partir des enfants bénéficiaires de prestations familiales ; son dénominateur est construit conformément au guide statistique de l'OIT. Voir Annexe D pour les dispositifs hors périmètre OIT néanmoins recensés.

Fichiers associés :
- annexe_B_fiches_institutionnelles.md : détail institution par institution (pendant institutionnel de cette annexe)
- annexe_E_definitions_indicateurs.md : définitions détaillées des indicateurs
- 00_pilotage/indicateurs_odd_regles_calcul.md : règles de calcul détaillées

Statut : structure initiale
-->

## Texte rédigé

<!-- NOTE_INTERNE
Le contenu de cette section (tableaux, graphiques, détail des numérateurs) est généré
automatiquement à partir de la base ESS et des décisions d'inclusion/exclusion du tableau
de bord (10_output/dashboard_settings.json), via `py 09_scripts/generer_annexe_c_visuels.py`
— sans navigateur, sans saisie manuelle — et se régénère à chaque mise à jour des données
ou des décisions (`rafraichir_ess.py`, puis édition des décisions dans l'onglet « Indicateurs »
du tableau de bord).

Ne pas modifier manuellement le contenu situé entre les marqueurs AUTO_GENERE : il sera
écrasé au prochain lancement du script. Le texte d'introduction ci-dessous, hors marqueurs,
peut être rédigé librement.
-->

Cette annexe détaille les indicateurs de couverture effective du chapitre 5 : pour chaque année, elle présente le taux, les régimes et prestations qui contribuent au numérateur et la population de référence. Pour les critères d’inclusion, voir l’annexe A.1 et, pour les dispositifs budgétaires, l’annexe A.4.

Les institutions sont désignées par leur sigle (voir la [Liste des sigles et acronymes](../01_pages_preliminaires/sigles_acronymes.md)). Les lignes « Dont » détaillent les effectifs par régime ou prestation.

**Comment retrouver le numérateur.** Pour une année donnée, additionner les lignes de détail du même tableau, sans y ajouter la ligne en gras « Numérateur ». Les cotisants communs à plusieurs branches sont présentés une seule fois ; les prestations sont détaillées séparément. Ne pas additionner les numérateurs de deux tableaux : ils répondent à des questions différentes et peuvent porter sur les mêmes personnes. La somme des déclarations ne constitue pas un décompte individuel dédoublonné.

**Agents publics hors CNSSAP.** La ligne « hypothèse Trésor » est une estimation, non une déclaration de cotisants. Elle entre dans le numérateur de C.9 et, par conséquent, dans les effectifs retranchés au dénominateur de C.8 ; elle est exclue du numérateur global de C.1.

*Sources des tableaux et figures C.1 à C.9 : ESS annuelles des institutions et populations de référence indiquées pour chaque indicateur. [N/D] signifie que la valeur n’est pas disponible pour ce calcul, même si un effectif partiel figure au chapitre 4 ; [N/A] signifie « non applicable ». Dans les tableaux, « < 0,05 % » indique un taux positif inférieur à 0,05 % et « 0,0 % » un taux réellement nul.*

---

<!-- AUTO_GENERE:global_131:DEBUT -->
## C.1 — ODD 1.3.1 — Global

**Définition (BIT/OIT).** Proportion de la population couverte par au moins une prestation en espèces de protection sociale ou cotisant activement à au moins un régime de sécurité sociale.

**Numérateur.** Le calcul national additionne les cotisants après regroupement des branches communes et les bénéficiaires des prestations retenues. Il inclut les repas scolaires du PAM, prestation en nature. Il ne mesure pas directement un nombre de personnes distinctes.

**Dénominateur.** Population totale.

**Formule.** Population couverte par au moins une prestation ou cotisant activement ÷ population totale × 100.


<p class="table-caption"><strong>Tableau C.1</strong> — Indicateur de couverture, numérateur et dénominateur — ODD 1.3.1 — Global (2019–2025)</p>

| | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|
| **Indicateur de couverture (%)** | **1,8** | **1,8** | **2,4** | **2,2** | **3,0** | **2,8** | **1,7** |
| **Numérateur (nombre de personnes)** | **1 715 433** | **1 687 762** | **2 344 287** | **2 262 834** | **3 188 896** | **3 111 478** | **1 900 698** |
| *Dont Cotisants actifs communs aux branches retenues (CNSS, cotisants)* | *676 179* | *508 708* | *591 130* | *613 761* | *578 272* | *800 486* | *[N/D]* |
| *↳ allocation de maternité (bénéf.)* | *0* | *108* | *167* | *414* | *167* | *390* | *[N/D]* |
| *↳ allocations familiales (bénéf.)* | *847 801* | *933 077* | *1 256 585* | *1 129 861* | *1 256 585* | *911 125* | *[N/D]* |
| *↳ allocations prénatales (bénéf.)* | *0* | *162* | *184* | *532* | *531* | *365* | *[N/D]* |
| *Dont Rente ou allocation d'incapacité — Risques professionnels (CNSS, bénéf.)* | *1 082* | *1 020* | *955* | *1 053* | *1 020* | *2 853* | *[N/D]* |
| *↳ allocation des frais funéraires (bénéf.)* | *[N/D]* | *589* | *849* | *533* | *[N/D]* | *[N/D]* | *[N/D]* |
| *↳ frais de réadaptation fonctionnelle  ou de reclassement de la victime (bénéf.)* | *[N/D]* | *[N/D]* | *[N/D]* | *677* | *[N/D]* | *[N/D]* | *[N/D]* |
| *↳ rentes de survivants (bénéf.)* | *1 476* | *1 608* | *1 845* | *1 781* | *1 608* | *1 107* | *[N/D]* |
| *Dont Pension d'invalidité — Pension (CNSS, bénéf.)* | *883* | *568* | *524* | *728* | *432* | *439* | *[N/D]* |
| *↳ Pension de retraite (bénéf.)* | *38 641* | *39 465* | *42 407* | *44 094* | *43 601* | *44 937* | *[N/D]* |
| *↳ Pension de retraite anticipée (bénéf.)* | *0* | *78* | *272* | *1 235* | *696* | *940* | *[N/D]* |
| *↳ Pension des survivants (bénéf.)* | *24 725* | *25 720* | *28 355* | *31 524* | *30 778* | *33 506* | *[N/D]* |
| *Dont Régime de base (CNSSAP, cotisants)* | *[N/D]* | *172 304* | *190 545* | *198 399* | *1 004 106* | *1 013 104* | *1 470 429* |
| *↳ Pension de retraite (bénéf.)* | *[N/D]* | *814* | *780* | *1 329* | *6 238* | *10 485* | *9 136* |
| *↳ Rente de survie au conjoint survivants (bénéf.)* | *[N/D]* | *50* | *114* | *184* | *738* | *2 378* | *[N/D]* |
| *↳ Rente de survie pour l'orphelin (bénéf.)* | *[N/D]* | *40* | *103* | *187* | *738* | *2 378* | *448* |
| *Dont CNSSAP, rubrique R2 (cotisants du complémentaire en 2025 ; prestations de transfèrement ci-dessous en 2022–2024)* | *[N/D]* | *[N/D]* | *[N/D]* | *[N/D]* | *[N/D]* | *[N/D]* | *262 419* |
| *↳ Pension de retraite (bénéf.)* | *[N/A]* | *[N/A]* | *[N/A]* | *3 653* | *4 522* | *2 510* | *[N/D]* |
| *↳ Rente de survie au conjoint survivants (bénéf.)* | *[N/A]* | *[N/A]* | *[N/A]* | *6 044* | *8 922* | *7 508* | *[N/D]* |
| *↳ Rente de survie pour l'orphelin (bénéf.)* | *[N/A]* | *[N/A]* | *[N/A]* | *549* | *8 922* | *720* | *[N/D]* |
| *Dont Prestations en cas d'accident du travail — Risques professionnels (CNSSAP, bénéf.)* | *[N/D]* | *[N/D]* | *[N/D]* | *[N/D]* | *[N/D]* | *2* | *2* |
| *↳ Prestations en cas de maladie professionnelle (bénéf.)* | *[N/D]* | *[N/D]* | *[N/D]* | *[N/D]* | *[N/D]* | *0* | *[N/D]* |
| *Dont Pension de retraite — Réforme de basculement (CNSSAP, bénéf.)* | *[N/D]* | *[N/D]* | *[N/D]* | *[N/D]* | *[N/D]* | *[N/D]* | *4 038* |
| *↳ Rente de survie au conjoint survivants (bénéf.)* | *[N/D]* | *[N/D]* | *[N/D]* | *[N/D]* | *[N/D]* | *[N/D]* | *4 383* |
| *↳ Rente de survie pour l'orphelin (bénéf.)* | *[N/D]* | *[N/D]* | *[N/D]* | *[N/D]* | *[N/D]* | *[N/D]* | *550* |
| *Dont Repas scolaires PAM — élèves servis sur site — PAM_R1 (PAM, bénéf.)* | *121 417* | *[N/D]* | *226 000* | *222 800* | *237 000* | *272 000* | *145 030* |
| *Dont Branche des pensions  de retraite et de réversion (SESOPA, cotisants)* | *1 815* | *1 815* | *1 815* | *1 815* | *2 315* | *2 315* | *2 315* |
| *↳ Pension de retraite contributive (bénéf.)* | *1 018* | *1 031* | *1 021* | *1 029* | *1 023* | *1 256* | *1 277* |
| *↳ Pension de réversion (rente viagère du conjoint survivant) (bénéf.)* | *396* | *605* | *636* | *652* | *682* | *674* | *671* |
| Dénominateur (population de référence)<span class="footnote">Sources du dénominateur — 2019–2024 : INS/RDC, canevas de collecte 2026 ; 2025 : extrapolation du bulletin à partir de la série INS 2019–2024.</span> | 92 947 442 | 95 989 998 | 99 148 932 | 102 396 968 | 105 789 731 | 109 276 265 | 112 871 299 |

<p class="fig-caption"><strong>Figure C.1</strong> — Évolution de l'indicateur de couverture (%) et du numérateur (effectifs) — ODD 1.3.1 — Global (2019–2025)</p>

<table style="width:100%; border-collapse:collapse;">
<tr><td style="width:50%; padding:4px;"><img src="/files/04_annexes/illustrations/annexe_C_global_131_indicateur.png" style="width:100%; height:auto;"></td><td style="width:50%; padding:4px;"><img src="/files/04_annexes/illustrations/annexe_C_global_131_numerateur.png" style="width:100%; height:auto;"></td></tr>
</table>

<!-- AUTO_GENERE:global_131:FIN -->

**Couverture globale en 2022.** Le calcul national inclut les repas scolaires : 2 262 834 personnes rapportées à une population de 102 396 968, soit **2,2 %**.

En 2025, le taux global repose sur les déclarations disponibles, hors CNSS. La variation par rapport à 2024 ne mesure donc pas, à elle seule, une baisse de la couverture nationale.

**Survie (tableaux 4.12 et 4.12 bis).** Le total des pensions exclut les rentes AT/MP et les frais funéraires. En 2025, il comprend 5 381 déclarations CNSSAP et 671 du SESOPA, sans dédoublonnage individuel.

---

<!-- AUTO_GENERE:ind_22_enfants:DEBUT -->
## C.2 — 2.2 Population 0–17 ans

**Définition (BIT/OIT).** Part des enfants de 0 à 17 ans qui bénéficient d’au moins une prestation de protection sociale destinée aux enfants ou aux familles. En RDC, le calcul inclut des prestations en espèces et une prestation en nature : les repas scolaires du PAM.

**Numérateur.** Le calcul national additionne les enfants bénéficiaires des allocations familiales, les bénéficiaires de rentes d’orphelin et les élèves bénéficiaires des repas scolaires du PAM (prestation en nature). Les données agrégées ne permettent pas d’éliminer les doubles comptes entre prestations.

**Dénominateur.** Population totale âgée de 0 à 17 ans.

**Formule.** Somme des effectifs retenus ÷ population totale âgée de 0 à 17 ans × 100.


<p class="table-caption"><strong>Tableau C.2</strong> — Indicateur de couverture, numérateur et dénominateur — 2.2 Population 0–17 ans (2019–2025)</p>

| | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|
| **Indicateur de couverture (%)** | **2,0** | **2,2** | **2,9** | **2,5** | **2,7** | **2,1** | **0,2** |
| **Numérateur (nombre de personnes)**<span class="footnote">Allocations familiales CNSS : estimation de 3,17 enfants par titulaire, non un décompte individuel (ONU, Household Size and Composition, 2019 ; moyenne des moins de 20 ans par foyer en RDC en 2013). Voir le tableau 4.6.</span> | **969 218** | **1 083 944** | **1 482 688** | **1 353 397** | **1 503 245** | **1 186 223** | **145 478** |
| *Dont allocations familiales — Prestations familiales (CNSS, bénéf.)* | *847 801* | *933 077* | *1 256 585* | *1 129 861* | *1 256 585* | *911 125* | *[N/D]* |
| *Dont Rente de survie pour l'orphelin — Régime de base (CNSSAP, bénéf.)* | *[N/D]* | *40* | *103* | *187* | *738* | *2 378* | *448* |
| *Dont Rente de survie pour l'orphelin — Réforme du transfert (CNSSAP, bénéf.)* | *[N/A]* | *[N/A]* | *[N/A]* | *549* | *8 922* | *720* | *[N/D]* |
| *Dont Repas scolaires PAM — élèves servis sur site — PAM_R1 (PAM, bénéf.)* | *121 417* | *150 827* | *226 000* | *222 800* | *237 000* | *272 000* | *145 030* |
| Dénominateur (population de référence)<span class="footnote">Sources du dénominateur — 2019–2024 : INS/RDC, canevas de collecte 2026 (part estimée des 0–17 ans) ; 2025 : extrapolation du bulletin à partir de la série INS 2019–2024.</span> | 48 797 407 | 50 394 749 | 51 954 040 | 53 553 614 | 55 222 240 | 56 932 934 | 58 716 063 |

<p class="fig-caption"><strong>Figure C.2</strong> — Évolution de l'indicateur de couverture (%) et du numérateur (effectifs) — 2.2 Population 0–17 ans (2019–2025)</p>

<table style="width:100%; border-collapse:collapse;">
<tr><td style="width:50%; padding:4px;"><img src="/files/04_annexes/illustrations/annexe_C_ind_22_enfants_indicateur.png" style="width:100%; height:auto;"></td><td style="width:50%; padding:4px;"><img src="/files/04_annexes/illustrations/annexe_C_ind_22_enfants_numerateur.png" style="width:100%; height:auto;"></td></tr>
</table>

<!-- AUTO_GENERE:ind_22_enfants:FIN -->

**Lecture de C.2.** De 2019 à 2025, le numérateur inclut les repas scolaires du PAM en plus des allocations familiales et des rentes d’orphelin documentées. En 2025, les effectifs déclarés sont rapportés à la population des 0–17 ans projetée à partir des effectifs historiques du bulletin (annexe A.5). Le taux est partiel : les allocations familiales de la CNSS ne sont pas renseignées. Faute d’identifiant commun, la somme peut compter deux fois un même enfant.

Les **272 000** enfants cités dans le récit du PAM en 2024 et les **145 030** élèves servis sur site en 2025 ne sont pas directement comparables : la définition de l’effectif retenu change, et le programme passe de six à cinq provinces (tableau 4.8).

---

<!-- AUTO_GENERE:ind_23_maternite:DEBUT -->
## C.3 — 2.3 Maternité

**Définition (BIT/OIT).** Proportion de femmes ayant accouché qui reçoivent une prestation en espèces de maternité.

**Numérateur.** Nombre de bénéficiaires de l'allocation de maternité de la CNSS. Les indemnités journalières de maternité sont exclues.

**Dénominateur.** Les naissances vivantes, renseignées ou estimées, servent d’approximation du nombre de femmes ayant accouché. Aucune correction des naissances multiples n’est documentée dans les valeurs utilisées.

**Formule.** Femmes bénéficiaires d'une prestation de maternité ÷ femmes ayant accouché × 100.


<p class="table-caption"><strong>Tableau C.3</strong> — Indicateur de couverture, numérateur et dénominateur — 2.3 Maternité (2019–2025)</p>

| | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|
| **Indicateur de couverture (%)** | **0,0** | **< 0,05** | **< 0,05** | **< 0,05** | **< 0,05** | **< 0,05** | **[N/D]** |
| **Numérateur (nombre de personnes)** | **0** | **108** | **167** | **414** | **167** | **390** | **[N/D]** |
| *Dont allocation de maternité — Prestations familiales (CNSS, bénéf.)* | *0* | *108* | *167* | *414* | *167* | *390* | *[N/D]* |
| Dénominateur (population de référence)<span class="footnote">Sources du dénominateur — 2019–2024 : estimation à partir de la population INS/RDC et du taux de natalité de DonnéesMondiales.com (source secondaire) ; 2025 : extrapolation du bulletin à partir des naissances estimées en 2019–2024 (population INS et taux de natalité de DonnéesMondiales.com).</span> | 3 950 266 | 4 050 778 | 4 154 340 | 4 259 714 | 4 369 116 | 4 469 399 | 4 581 141 |

<p class="fig-caption"><strong>Figure C.3</strong> — Évolution de l'indicateur de couverture (%) et du numérateur (effectifs) — 2.3 Maternité (2019–2025)</p>

<table style="width:100%; border-collapse:collapse;">
<tr><td style="width:50%; padding:4px;"><img src="/files/04_annexes/illustrations/annexe_C_ind_23_maternite_indicateur.png" style="width:100%; height:auto;"></td><td style="width:50%; padding:4px;"><img src="/files/04_annexes/illustrations/annexe_C_ind_23_maternite_numerateur.png" style="width:100%; height:auto;"></td></tr>
</table>

<!-- AUTO_GENERE:ind_23_maternite:FIN -->

---

<!-- AUTO_GENERE:ind_24_handicap:DEBUT -->
## C.4 — 2.4 Handicap / invalidité

**Définition (BIT/OIT).** Proportion de personnes en situation de handicap grave qui reçoivent une prestation en espèces d'invalidité.

**Numérateur.** Nombre de personnes en situation de handicap grave percevant une prestation en espèces d'invalidité.

**Dénominateur.** Population estimée de personnes en situation de handicap grave.

**Formule.** Bénéficiaires de prestations d'invalidité ÷ population en situation de handicap grave × 100.


<p class="table-caption"><strong>Tableau C.4</strong> — Indicateur de couverture, numérateur et dénominateur — 2.4 Handicap / invalidité (2019–2025)</p>

| | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|
| **Indicateur de couverture (%)** | **0,1** | **0,1** | **< 0,05** | **0,1** | **< 0,05** | **0,1** | **[N/D]** |
| **Numérateur (nombre de personnes)** | **1 965** | **1 588** | **1 479** | **1 781** | **1 452** | **3 292** | **[N/D]** |
| *Dont Rente ou allocation d'incapacité — Risques professionnels (CNSS, bénéf.)* | *1 082* | *1 020* | *955* | *1 053* | *1 020* | *2 853* | *[N/D]* |
| *Dont Pension d'invalidité — Pension (CNSS, bénéf.)* | *883* | *568* | *524* | *728* | *432* | *439* | *[N/D]* |
| Dénominateur (population de référence)<span class="footnote">Sources du dénominateur — 2019–2024 : estimation BIT/OMS, 3 % de la population (INS/RDC) ; 2025 : 3 % de la population totale extrapolée par le bulletin à partir de la série INS 2019–2024.</span> | 2 788 423 | 2 879 700 | 2 974 468 | 3 071 909 | 3 173 692 | 3 278 288 | 3 386 139 |

<p class="fig-caption"><strong>Figure C.4</strong> — Évolution de l'indicateur de couverture (%) et du numérateur (effectifs) — 2.4 Handicap / invalidité (2019–2025)</p>

<table style="width:100%; border-collapse:collapse;">
<tr><td style="width:50%; padding:4px;"><img src="/files/04_annexes/illustrations/annexe_C_ind_24_handicap_indicateur.png" style="width:100%; height:auto;"></td><td style="width:50%; padding:4px;"><img src="/files/04_annexes/illustrations/annexe_C_ind_24_handicap_numerateur.png" style="width:100%; height:auto;"></td></tr>
</table>

<!-- AUTO_GENERE:ind_24_handicap:FIN -->

**Invalidité et incapacité.** C.4 additionne les pensions d’invalidité non professionnelle et les prestations d’incapacité professionnelle de la CNSS, sans dédoublonnage individuel (tableau 4.9). Les **3 292** de 2024 ne sont donc pas nécessairement des personnes distinctes. Les prestations de réparation professionnelle de la CNSSAP ne sont pas des pensions d’invalidité générale ; une valeur manquante ne vaut pas zéro.

---

<!-- AUTO_GENERE:ind_25_atmp:DEBUT -->
## C.5 — 2.5 AT/MP

**Définition (BIT/OIT).** Proportion de la main-d'œuvre couverte par un régime assurant une protection en cas d'accident du travail ou de maladie professionnelle.

**Numérateur.** Nombre de personnes appartenant à la main-d'œuvre et couvertes en cas d'accident du travail ou de maladie professionnelle.

**Dénominateur.** Main-d'œuvre totale, composée des personnes en emploi et des personnes au chômage.

**Formule.** Main-d'œuvre couverte contre les accidents du travail et maladies professionnelles ÷ main-d'œuvre totale × 100.


<p class="table-caption"><strong>Tableau C.5</strong> — Indicateur de couverture, numérateur et dénominateur — 2.5 AT/MP (2019–2025)</p>

| | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|
| **Indicateur de couverture (%)** | **1,4** | **1,0** | **1,1** | **1,1** | **1,0** | **1,4** | **[N/D]** |
| **Numérateur (nombre de personnes)** | **678 737** | **511 336** | **593 930** | **616 595** | **580 900** | **804 446** | **[N/D]** |
| *Dont Risques professionnels (CNSS, cotisants)* | *676 179* | *508 708* | *591 130* | *613 761* | *578 272* | *800 486* | *[N/D]* |
| *↳ Rente ou allocation d'incapacité (bénéf.)* | *1 082* | *1 020* | *955* | *1 053* | *1 020* | *2 853* | *[N/D]* |
| *↳ rentes de survivants (bénéf.)* | *1 476* | *1 608* | *1 845* | *1 781* | *1 608* | *1 107* | *[N/D]* |
| Dénominateur (population de référence)<span class="footnote">Sources du dénominateur — 2019–2024 : INS/RDC, canevas de collecte 2026 (population active estimée) ; 2025 : extrapolation du bulletin à partir de la série INS 2019–2024.</span> | 50 191 619 | 51 642 619 | 53 143 828 | 54 679 981 | 56 280 137 | 57 916 420 | 59 598 566 |

<p class="fig-caption"><strong>Figure C.5</strong> — Évolution de l'indicateur de couverture (%) et du numérateur (effectifs) — 2.5 AT/MP (2019–2025)</p>

<table style="width:100%; border-collapse:collapse;">
<tr><td style="width:50%; padding:4px;"><img src="/files/04_annexes/illustrations/annexe_C_ind_25_atmp_indicateur.png" style="width:100%; height:auto;"></td><td style="width:50%; padding:4px;"><img src="/files/04_annexes/illustrations/annexe_C_ind_25_atmp_numerateur.png" style="width:100%; height:auto;"></td></tr>
</table>

<!-- AUTO_GENERE:ind_25_atmp:FIN -->

**Composition du numérateur.** C.5 additionne les cotisants CNSS, les bénéficiaires de prestations d’incapacité et les rentes de survivants AT/MP, et non les accidents. Les 1 107 rentes de survivants en 2024 sont estimées, non dénombrées (ESS CNSS ; voir le tableau 4.12 bis).

**Estimation du dénominateur 2025.** L’INS n’ayant été sollicité que pour 2019–2024, le bulletin prolonge d’un an la série de population active estimée à partir du canevas INS. Le taux de croissance annuel moyen de 2019 à 2024 (2,90 %) est appliqué à l’effectif de 2024, avant arrondi à la personne. Il ne s’agit pas d’une observation INS pour 2025. Faute de numérateur AT/MP, le taux de couverture 2025 reste non disponible.

---

<!-- AUTO_GENERE:ind_26_chomage:DEBUT -->
## C.6 — 2.6 Chômage

**Définition (BIT/OIT).** Proportion de personnes au chômage qui reçoivent une prestation en espèces de chômage.

**Numérateur.** Nombre de personnes au chômage percevant effectivement une allocation de chômage en espèces.

**Dénominateur.** Nombre total de personnes au chômage selon la définition du BIT.

**Formule.** Chômeurs indemnisés ÷ nombre total de chômeurs × 100.


*[N/A] — aucun régime d'assurance chômage n'existe dans le périmètre du bulletin. Aucune allocation de chômage ne peut donc être mesurée.*

<!-- AUTO_GENERE:ind_26_chomage:FIN -->

---

<!-- AUTO_GENERE:ind_27_vieillesse:DEBUT -->
## C.7 — 2.7 Vieillesse

**Définition (BIT/OIT).** Proportion de personnes ayant atteint l'âge légal de la retraite qui reçoivent une prestation de vieillesse contributive ou non contributive.

**Numérateur.** Nombre de bénéficiaires d'une pension de vieillesse, y compris les pensions de retraite anticipée. Ces dernières peuvent concerner des personnes âgées de moins de 60 ans.

**Dénominateur.** Population totale âgée de 60 ans et plus. Ce seuil unique correspond à l'âge d'ouverture du droit à pension CNSS ; la mise à la retraite d'office intervient à 65 ans.

**Formule.** Bénéficiaires de prestations de vieillesse ÷ population ayant atteint l'âge légal de la retraite × 100.


<p class="table-caption"><strong>Tableau C.7</strong> — Indicateur de couverture, numérateur et dénominateur — 2.7 Vieillesse (2019–2025)</p>

| | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|
| **Indicateur de couverture (%)** | **1,0** | **1,0** | **1,0** | **1,1** | **1,1** | **1,1** | **[N/D]** |
| **Numérateur (nombre de personnes)** | **39 659** | **41 388** | **44 480** | **51 340** | **56 080** | **60 128** | **[N/D]** |
| *Dont Pension de retraite — Pension (CNSS, bénéf.)* | *38 641* | *39 465* | *42 407* | *44 094* | *43 601* | *44 937* | *[N/D]* |
| *↳ Pension de retraite anticipée (bénéf.)* | *0* | *78* | *272* | *1 235* | *696* | *940* | *[N/D]* |
| *Dont Pension de retraite — Régime de base (CNSSAP, bénéf.)* | *[N/D]* | *814* | *780* | *1 329* | *6 238* | *10 485* | *[N/D]* |
| *Dont Pension de retraite — Réforme du transfert (CNSSAP, bénéf.)* | *[N/A]* | *[N/A]* | *[N/A]* | *3 653* | *4 522* | *2 510* | *[N/D]* |
| *Dont Pension de retraite contributive — SESOPA_R1 (SESOPA, bénéf.)* | *1 018* | *1 031* | *1 021* | *1 029* | *1 023* | *1 256* | *[N/D]* |
| Dénominateur (population de référence)<span class="footnote">Sources du dénominateur — 2019–2024 : INS/RDC, canevas de collecte 2026 ; 2025 : extrapolation du bulletin à partir de la série INS 2019–2024.</span> | 3 996 740 | 4 223 560 | 4 461 702 | 4 710 261 | 4 972 117 | 5 245 261 | 5 538 337 |

<p class="fig-caption"><strong>Figure C.7</strong> — Évolution de l'indicateur de couverture (%) et du numérateur (effectifs) — 2.7 Vieillesse (2019–2025)</p>

<table style="width:100%; border-collapse:collapse;">
<tr><td style="width:50%; padding:4px;"><img src="/files/04_annexes/illustrations/annexe_C_ind_27_vieillesse_indicateur.png" style="width:100%; height:auto;"></td><td style="width:50%; padding:4px;"><img src="/files/04_annexes/illustrations/annexe_C_ind_27_vieillesse_numerateur.png" style="width:100%; height:auto;"></td></tr>
</table>

<!-- AUTO_GENERE:ind_27_vieillesse:FIN -->

**Rapprochement avec le tableau 4.1.** Les effectifs concordent de 2019 à 2024 (voir C.10 pour la comparaison avec le premier bulletin). En 2025, les **14 451** pensions renseignées au tableau 4.1 constituent un total partiel. La population de 60 ans et plus est projetée, mais le numérateur de C.7 manque : le taux reste non disponible.

---

<!-- AUTO_GENERE:ind_28_vulnerables:DEBUT -->
## C.8 — 2.8 Vulnérables / assistance

**Définition (BIT/OIT).** Proportion de personnes vulnérables qui reçoivent une intervention d'assistance sociale, en espèces ou en nature.

**Numérateur.** Somme des enfants bénéficiaires de prestations familiales et des enfants servis par les repas scolaires PAM.

**Dénominateur.** Population totale, moins les cotisants actifs dédupliqués, TRESOR inclus, et les bénéficiaires de pensions de vieillesse.

**Formule.** Enfants bénéficiaires de prestations familiales + enfants servis par les repas scolaires PAM, le tout ÷ population vulnérable × 100.


<p class="table-caption"><strong>Tableau C.8</strong> — Indicateur de couverture, numérateur et dénominateur — 2.8 Vulnérables / assistance (2019–2025)</p>

| | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|
| **Indicateur de couverture (%)** | **1,1** | **1,2** | **1,5** | **1,4** | **1,5** | **1,1** | **[N/D]** |
| **Numérateur (nombre de personnes)**<span class="footnote">Un enfant peut être compté au titre des prestations familiales et des repas scolaires. Voir le tableau C.2 pour les allocations familiales et le tableau 4.8 pour le changement de périmètre des repas scolaires en 2025.</span> | **969 218** | **1 083 944** | **1 482 688** | **1 353 397** | **1 503 245** | **1 186 223** | **145 478** |
| *Dont allocations familiales — Prestations familiales (CNSS, bénéf.)* | *847 801* | *933 077* | *1 256 585* | *1 129 861* | *1 256 585* | *911 125* | *[N/D]* |
| *Dont Rente de survie pour l'orphelin — Régime de base (CNSSAP, bénéf.)* | *[N/D]* | *40* | *103* | *187* | *738* | *2 378* | *448* |
| *Dont Rente de survie pour l'orphelin — Réforme du transfert (CNSSAP, bénéf.)* | *[N/A]* | *[N/A]* | *[N/A]* | *549* | *8 922* | *720* | *[N/D]* |
| *Dont Repas scolaires PAM — élèves servis sur site — PAM_R1 (PAM, bénéf.)* | *121 417* | *150 827* | *226 000* | *222 800* | *237 000* | *272 000* | *145 030* |
| Dénominateur (population de référence)<span class="footnote">La population vulnérable est estimée à partir des séries des tableaux C.1, C.7 et C.9.</span> | 90 779 121 | 93 815 115 | 96 888 535 | 100 107 080 | 103 530 092 | 106 686 336 | [N/D] |

<p class="fig-caption"><strong>Figure C.8</strong> — Évolution de l'indicateur de couverture (%) et du numérateur (effectifs) — 2.8 Vulnérables / assistance (2019–2025)</p>

<table style="width:100%; border-collapse:collapse;">
<tr><td style="width:50%; padding:4px;"><img src="/files/04_annexes/illustrations/annexe_C_ind_28_vulnerables_indicateur.png" style="width:100%; height:auto;"></td><td style="width:50%; padding:4px;"><img src="/files/04_annexes/illustrations/annexe_C_ind_28_vulnerables_numerateur.png" style="width:100%; height:auto;"></td></tr>
</table>

<!-- AUTO_GENERE:ind_28_vulnerables:FIN -->

**Repas scolaires.** De 2021 à 2024, les tableaux C.1 et C.8 reprennent les effectifs du récit des rapports annuels du PAM ; en 2025, ils ne comptent que les élèves servis sur site (ESS PAM ; voir les deux séries au tableau 4.8). Le passage de 272 000 à **145 030** ne mesure donc pas une variation à périmètre constant. En 2025, le numérateur de C.8 est disponible, mais pas le taux : les numérateurs de C.7 et C.9 à retrancher de la population totale projetée manquent.

---

<!-- AUTO_GENERE:ind_29_cotisants:DEBUT -->
## C.9 — 2.9 Cotisants actifs retraite

**Définition (BIT/OIT).** Proportion de la population en âge de travailler qui cotise activement à un régime de retraite contributif.

**Numérateur.** Nombre de personnes cotisant activement à un régime de retraite contributif.

**Dénominateur.** Population en âge de travailler (15–64 ans). La source et l’approximation utilisées dépendent de l’année.

**Formule.** Cotisants actifs à un régime de retraite ÷ population en âge de travailler (15-64 ans) × 100.


<p class="table-caption"><strong>Tableau C.9</strong> — Indicateur de couverture, numérateur et dénominateur — 2.9 Cotisants actifs retraite (2019–2025)</p>

| | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|
| **Indicateur de couverture (%)** | **4,5** | **4,4** | **4,4** | **4,3** | **4,2** | **4,7** | **[N/D]** |
| **Numérateur (nombre de personnes)**<span class="footnote">Pour la CNSSAP, les cotisants du régime complémentaire 2023–2024 sont présentés dans l'Annexe B mais exclus de cet indicateur : l'absence d'identifiant commun ne permet pas de vérifier qu'ils sont distincts des cotisants du régime de base.</span> | **2 128 662** | **2 133 495** | **2 215 917** | **2 238 548** | **2 203 559** | **2 529 801** | **[N/D]** |
| *Dont Pension (CNSS, cotisants)* | *676 179* | *508 708* | *591 130* | *613 761* | *578 272* | *800 486* | *[N/D]* |
| *Dont Régime de base (CNSSAP, cotisants)* | *[N/D]* | *172 304* | *190 545* | *198 399* | *1 004 106* | *1 013 104* | *[N/D]* |
| *Dont Branche des pensions  de retraite et de réversion (SESOPA, cotisants)* | *1 815* | *1 815* | *1 815* | *1 815* | *2 315* | *2 315* | *[N/D]* |
| *Dont hypothèse Trésor — agents publics estimés hors CNSSAP, avant exclusion des régimes spéciaux* | *1 450 668* | *1 450 668* | *1 432 427* | *1 424 573* | *618 866* | *713 896* | *[N/D]* |
| Dénominateur (population de référence)<span class="footnote">Sources du dénominateur — 2019–2024 : INS/RDC, canevas de collecte 2026 (approximation : population active de 15 ans et plus moins les 65 ans et plus) ; 2025 : extrapolation du bulletin à partir de la série INS 2019–2024.</span> | 47 589 090 | 48 858 909 | 50 169 360 | 51 505 675 | 52 894 866 | 54 310 304 | 55 764 421 |

<p class="fig-caption"><strong>Figure C.9</strong> — Évolution de l'indicateur de couverture (%) et du numérateur (effectifs) — 2.9 Cotisants actifs retraite (2019–2025)</p>

<table style="width:100%; border-collapse:collapse;">
<tr><td style="width:50%; padding:4px;"><img src="/files/04_annexes/illustrations/annexe_C_ind_29_cotisants_indicateur.png" style="width:100%; height:auto;"></td><td style="width:50%; padding:4px;"><img src="/files/04_annexes/illustrations/annexe_C_ind_29_cotisants_numerateur.png" style="width:100%; height:auto;"></td></tr>
</table>

<!-- AUTO_GENERE:ind_29_cotisants:FIN -->

**Cotisants déclarés et estimation.** De 2019 à 2024, la différence entre le numérateur C.9 et le total déclaré du tableau 4.3 est exactement la ligne « hypothèse Trésor » : en 2024, **1 815 905 déclarés + 713 896 estimés = 2 529 801**. Cette estimation n’exclut pas tous les régimes spéciaux. En 2025, le chapitre recense **1 472 744** cotisants déclarés (1 470 429 du régime de base CNSSAP et 2 315 du SESOPA) ; il n’existe pas de numérateur C.9 pour cette année. Les 262 419 du complémentaire en C.1 ne sont pas une déclaration de cotisants du transfèrement et ne s’ajoutent pas au total du tableau 4.3. La projection 2025 prolonge l’approximation des effectifs de 15–64 ans utilisée en 2019–2024 ; elle ne constitue pas un décompte direct.

## C.10 — Réconciliation avec le premier bulletin (2019–2022)

**Couverture globale en 2022.** Le [premier bulletin, tableau 23, notes 44 et 45](<../06_sources/bulletins_rdc/Bulletin Statistique RDC- premiere édition.pdf>) cite une estimation de l’OIT de **5,2 %**. Elle utilise notamment l’effectif de la fonction publique en 2020 pour estimer le nombre de cotisants de la CNSSAP. Le calcul national du présent bulletin (tableaux 5.3 et C.1) retient **2,2 %** pour 2022. Il s’agit de deux calculs pour la même année, non d’une évolution de la couverture.

Le tableau ci-dessous rapproche les valeurs publiées dans le premier Bulletin statistique de la protection sociale en RDC et les valeurs des mêmes années recalculées selon les règles retenues dans la présente édition. Les valeurs sont arrondies à une décimale dans la colonne de recalcul. Une absence de comparabilité signifie que le concept, et non seulement la source, a changé.

<p class="table-caption"><strong>Tableau C.10</strong> — Réconciliation des indicateurs avec le premier bulletin (2019–2022)</p>
| Sous-indicateur | Premier bulletin : 2019 / 2020 / 2021 / 2022 | Méthode actuelle recalculée : 2019 / 2020 / 2021 / 2022 | Réconciliation et comparabilité |
|---|---|---|---|
| Enfants | 1,78 % / 1,90 % / 2,47 % / 2,15 % | 2,0 % / 2,2 % / 2,9 % / 2,5 % | Les deux éditions visent les moins de 18 ans et utilisent le facteur CNSS de 3,17. C.2 inclut les repas scolaires du PAM sur les quatre années et, en 2022, 549 orphelins du transfèrement absents du tableau 14 du premier bulletin. Les estimations de population diffèrent aussi : l’écart entre éditions ne mesure pas une évolution de la couverture. |
| AT/MP | 2,14 % / 1,62 % / 1,76 % / 1,76 % | 1,4 % / 1,0 % / 1,1 % / 1,1 % | Le numérateur de 2022 reste 616 595 personnes. La rupture provient du dénominateur : la population active de l'ancien bulletin est remplacée par la force de travail de 15 ans et plus de la série actuelle. Comparabilité limitée. |
| Vieillesse | 0,94 % / 0,93 % / 0,98 % / 1,03 % | 1,0 % / 1,0 % / 1,0 % / 1,1 % | Les deux éditions incluent la retraite anticipée CNSS. C.7 utilise la population de 60 ans et plus et inclut le SESOPA ainsi que le transfèrement renseigné en 2022 ; il ne reprend pas les 845 retraités CNSSAP archivés pour 2019. Comparabilité partielle. |
| Invalidité / handicap | 0 % / 0 % / 0 % / 0 % | 0,1 % / 0,1 % / < 0,05 % / 0,1 % | Le numérateur reste composé des pensions d'invalidité et des rentes d'incapacité. Les zéros du premier bulletin sont reproduits à la précision de cette édition. |
| Personnes vulnérables — assistance sociale | 0,94 % / 1,00 % / 1,31 % / 1,14 % | 0,9 % / 1,0 % / 1,5 % / 1,4 % | Le dénominateur actuel retire les cotisants actifs dédupliqués, TRESOR inclus, et les pensionnés de vieillesse. À partir de 2021, le numérateur ajoute les repas scolaires PAM ; il ne déduplique pas un éventuel recoupement avec les prestations familiales. Comparabilité limitée. |
| Cotisants et couverture statutaire des actifs | 2,76 % / 2,25 % / 2,41 % / 2,42 % | 4,5 % / 4,4 % / 4,4 % / 4,3 % | L’ancien indicateur rapportait les cotisants et les bénéficiaires de prestations de long terme à la population active. C.9 rapporte les seuls cotisants actifs, y compris les agents publics estimés hors CNSSAP, à la population de 15 à 64 ans. Les deux taux ne sont pas directement comparables. |
| Maternité | Pas de série de couverture publiée selon le format actuel | 0,0 % / < 0,05 % / < 0,05 % / < 0,05 % | Le numérateur actuel est limité aux bénéficiaires de l'allocation de maternité CNSS, à l'exclusion des indemnités journalières. Le dénominateur est constitué des naissances vivantes estimées (annexe A.5). Nouvelle série. |
| Chômage | Absence de régime constatée | N/A | Aucun régime d'assurance chômage n'est identifié dans les deux éditions. La présente édition affiche donc N/A plutôt qu'un taux nul. |

*Sources : premier Bulletin statistique de la protection sociale en RDC, tableaux 13 à 20 ; pour la présente édition, ESS annuelles et populations de référence des tableaux C.1 à C.9.*
