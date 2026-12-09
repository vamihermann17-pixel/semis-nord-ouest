# Validation

## 1. Pluie journalière meteoblue : rejetée

Normale 1991–2020, moyenne des 25 points :

| | meteoblue | CHIRPS (cellule) |
|---|---|---|
| Pluie annuelle | 1 157 mm | 1 268 mm |
| Jours ≥ 1 mm | 157 / an | 109 / an |
| Jours ≥ 20 mm | 8 / an | 16 / an |

La pluie meteoblue est étalée sur trop de jours (« bruine ») : les séquences sèches disparaissent.

**Dérive dans le temps** (1983–2024, moyenne des 25 points) :

| | meteoblue | CHIRPS |
|---|---|---|
| Pente de Sen, pluie annuelle | −48 mm / décennie (p = 0,001) | +35 mm / décennie (p = 0,010) |
| Pente de Sen, jours de pluie | −7,7 j / décennie (p < 0,001) | +0,6 j / décennie (p = 0,65) |
| Rapport meteoblue / CHIRPS | 1,07 (1980s) → 0,97 → 0,91 → 0,87 → 0,84 (2020s) | |
| Corrélation interannuelle (pluie annuelle) | r = 0,37 | |

La baisse des pluies de meteoblue (rupture vers 2000) n'est pas confirmée par CHIRPS : elle est
très probablement un artefact.

**Correction testée** (`correction_pluie.py`) : ajustement de la fréquence des jours de pluie (LOCI,
Schmidli et al. 2006) puis quantile mapping empirique (fenêtre de 3 mois), validation croisée
(A : calage 1983–2003, test 2004–2024 ; B : l'inverse). Biais résiduels sur la période de test :

| Indicateur | biais brut A / B | biais corrigé A / B |
|---|---|---|
| Pluie annuelle (mm) | −154 / −17 | −136 / +201 |
| Jours de pluie | +39 / +56 | −18 / +17 |
| Jours ≥ 20 mm | −7,5 / −7,7 | −0,4 / +1,6 |
| Démarrage (j) | −1 / −8 | +11 / −13 |
| Longueur de saison (j) | −4 / +8 | −19 / +13 |

La correction règle la fréquence et l'intensité des pluies mais pas la dérive : l'hypothèse de
stationnarité du biais ne tient pas. **Décision : pluie CHIRPS seule, 1983–2024.** L'ETo vient de NASA POWER
(section 5).

## 2. Effet de la source sur les paramètres saisonniers (1983–2024, moyenne des 25 points)

| Paramètre | CHIRPS | meteoblue brut | r interannuel |
|---|---|---|---|
| Jours de pluie en saison | 86 | 136 | 0,25 |
| Pauses ≥ 7 j / saison | 1,5 | 0,5 | 0,08 |
| Plus longue pause (j) | 9,0 | 6,7 | 0,38 |
| Intensité (mm / jour de pluie) | 13,4 | 8,0 | 0,39 |
| Fin de saison | 13/11 | 11/11 | 0,75 |

(`analyse_saison/resume_saison.json`, clé `comparaison_meteoblue` ; valeurs ci-dessus calculées
avec une réserve utile de 100 mm, avant l'utilisation de SoilGrids.)

## 3. Sensibilité (`sensibilite_saison.py`, figure 6)

15 variantes, un facteur à la fois, autour de la configuration retenue :

| Facteur | Effet principal |
|---|---|
| Seuil de démarrage 15 → 30 mm / 3 j | démarrage moyen 17/04 → 03/06 ; saison 217 → 170 j ; **tendance du démarrage −2,1 → +4,7 j / décennie** |
| Séquence sèche tolérée 7 → 14 j | faux départs 0,16 → 0,03 / an |
| Début de recherche 01/03 → 15/04 | démarrage +9 j |
| Réserve utile × 0,5 → × 1,5 | fin de saison 03/11 → 04/12 ; pauses ≥ 7 j 1,1 → 2,2 |
| ETo × 0,9 → × 1,1 | fin de saison 25/11 → 16/11 (± 5 j) |
| Seuil de jour de pluie 0,5 → 2,5 mm | effet faible |
| CHIRPS bilinéaire au lieu de la cellule | jours de pluie 86 → 110, pauses 1,7 → 1,0 (lissage) |

**Résultats robustes** (même sens dans les 15 variantes) : hausse de la pluie de saison
(+15 à +40 mm / décennie), recul de la fin de saison (+1,2 à +2,5 j / décennie), pas d'allongement
des pauses, contribution saisonnière stable (≈ 91 %), gradient nord-sud.
**Non robuste** : sens de la tendance du démarrage ; significativité de la hausse des pluies
(p de 0,02 à 0,36).

(Valeurs avec l'ETo NASA POWER ; les résultats avec l'ETo meteoblue sont gardés dans
`analyse_saison/*_ETo_meteoblue.json`.)

## 4. Vérifications de la page web
- Fenêtres de semis continues après lissage sur 15 j (sans lissage, 42 années donnent des courbes
  en dents de scie et des fenêtres trouées).
- Points du sud (P26, P30) : réussite maximale < 80 % pour certaines cultures (pauses de milieu de
  saison) ; la page affiche alors la « période la moins risquée ».
- Contrôlé dans le navigateur : bureau 1280 px, mobile 375 px, thème sombre, aucune erreur console.

## 5. ETo meteoblue comparée à NASA POWER (`eto_power.py`, `comparer_eto.py`, figure 7)

ETo FAO-56 Penman-Monteith recalculée avec NASA POWER (AG), 25 points, 1984–2024 :

| | meteoblue | POWER |
|---|---|---|
| ETo moyenne | 4,78 mm/j (1 748 mm/an) | 5,19 mm/j (1 895 mm/an) |
| Corrélation journalière | r = 0,78 | |
| Corrélation interannuelle (zone) | r = 0,23 | |
| Tendance ETo annuelle | **+19,7 mm / décennie (p < 0,001)** | +1,4 mm / décennie (p = 0,92) |
| Tendance température | +0,21 °C / décennie (p < 0,001) | +0,12 °C / décennie (p = 0,14) |
| Tendance rayonnement | +0,12 MJ/m²/j / décennie (p = 0,003) | −0,07 (p = 0,05) |

meteoblue sous-estime l'ETo de saison sèche (−0,6 à −0,7 mm/j de janvier à juin) mais est proche
de POWER de septembre à novembre (3,75–4,84 contre 3,89–4,59 mm/j), période qui fixe la fin de
saison. La tendance de l'ETo meteoblue (réchauffement et rayonnement en hausse) n'est pas
confirmée par POWER.

**Effet sur la fin de saison** (pluie CHIRPS, RU SoilGrids) : 18/11 avec meteoblue contre 20/11
avec POWER ; écart moyen −1,7 j, écart absolu moyen 3,4 j, r interannuel 0,90 ; tendances
identiques (+1,24 et +1,27 j / décennie). Le choix de l'ETo ne change pas les résultats.

**Décision : ETo NASA POWER** (pas de dérive, chaîne entièrement libre et reproductible). POWER ne
donne pas de rayonnement journalier avant 1984 : l'année 1983 utilise la moyenne 1984–2024 de
chaque jour de l'année au point. Effet du changement sur la zone : fin de saison 18/11 → 20/11,
tendance +1,37 → +1,43 j / décennie (p = 0,13) ; significative (p < 0,05) à 8 points (P2, P6, P7,
P9, P10, P11, P12, P35) au lieu de 4 ; autres paramètres inchangés à ± 0,1 près.

## 6. Second produit de pluie : TAMSAT v3.1 (`tamsat_points.py`, `verifier_tamsat.py`, figure 8)

TAMSAT v3.1 (infrarouge thermique Meteosat calé sur pluviomètres, même grille 0,25° que CHIRPS),
même configuration (ETo POWER, RU SoilGrids), 25 points, 1983–2024.

| | CHIRPS | TAMSAT |
|---|---|---|
| Pluie annuelle | 1 250 mm | 1 205 mm |
| Jours ≥ 1 mm / an | 109 | 135 |
| Jours ≥ 20 mm / an | 15,8 | 9,7 |
| Rapport TAMSAT / CHIRPS par décennie | 0,98 – 0,94 – 0,98 – 0,98 – 0,96 (pas de dérive, p = 1,0) | |
| r interannuel pluie annuelle (zone) | 0,69 | |

| Paramètre (zone) | CHIRPS | TAMSAT | r interannuel | Sen CHIRPS (p) | Sen TAMSAT (p) | points de même sens |
|---|---|---|---|---|---|---|
| Démarrage | 02/05 | 02/05 | **0,36** | +0,6 j (0,67) | −1,5 j (0,19) | 16 / 25 |
| Fin | 20/11 | 21/11 | **0,94** | +1,4 j (0,13) | +0,7 j (0,54) | 18 / 25 |
| Pluie de saison | 1 144 mm | 1 083 mm | 0,64 | **+31 mm (0,05)** | **+28 mm (0,008)** | 23 / 25 |
| Pluie annuelle | 1 250 mm | 1 205 mm | 0,69 | **+35 mm (0,010)** | **+26 mm (0,003)** | |
| Pauses ≥ 7 j | 1,7 | 0,9 | 0,40 | −0,11 (0,19) | −0,13 (0,03) | 24 / 25 |
| Jours de pluie en saison | 87 | 112 | 0,68 | +0,5 (0,69) | +2,7 (0,04) | |

TAMSAT a lui aussi plus de petites pluies et moins de fortes pluies que CHIRPS : le **niveau**
des pauses et des jours de pluie dépend du produit ; les dates moyennes et la pluie de saison
non. La fin de saison varie d'une année à l'autre de la même façon (r = 0,94) ; le démarrage
annuel, lui, diffère beaucoup d'un produit à l'autre (r = 0,36) : la date de démarrage d'une
année donnée est incertaine, sa climatologie (médiane, quartiles) ne l'est pas.

## 7. Tests de tendance stricts (`tendances_robustes.py`)

Mann-Kendall modifié de Hamed & Rao (1998) (autocorrélation des rangs ; facteur de correction
borné à 1), correction FDR de Benjamini-Hochberg sur les 25 points (q = 0,10, Wilks 2016),
significativité de champ par 2 000 permutations des années appliquées à tous les points
(simples, puis par blocs de 5 ans, plus prudentes).

| Paramètre | Source | p zone (HR) | points p < 0,05 | après FDR | p champ (perm. / blocs) |
|---|---|---|---|---|---|
| Pluie annuelle | CHIRPS | 0,010 | 13 | 16 | 0,019 / 0,103 |
| | TAMSAT | 0,003 | 22 | 23 | 0,005 / 0,017 |
| Pluie de saison | CHIRPS | 0,054 | 6 | 0 | 0,056 / 0,229 |
| | TAMSAT | 0,008 | 12 | 13 | 0,019 / 0,026 |
| Fin de saison | CHIRPS | 0,126 | 7 | 0 | 0,053 / 0,158 |
| | TAMSAT | 0,537 | 0 | 0 | 1,0 / 1,0 |
| Démarrage | CHIRPS | 0,673 | 3 | 0 | 0,17 / 0,34 |
| | TAMSAT | 0,273 | 2 | 2 | 0,31 / 0,24 |
| Pauses ≥ 7 j | CHIRPS | 0,193 | 2 | 0 | 0,28 / 0,32 |
| | TAMSAT | 0,025 | 1 | 0 | 0,61 / 0,77 |

La correction de Hamed-Rao change peu les p (autocorrélation faible). Les tests multiples et la
corrélation spatiale, eux, comptent : les « 8 points où la fin de saison recule
significativement » (section 5) ne sont pas significatifs collectivement.

## 8. Pluviomètres seuls : GPCC Full Data Monthly v2022 (`verifier_gpcc.py`, figure 9)

GPCC (0,5°, interpolation de pluviomètres, sans satellite) s'arrête en 2020. Comparaison des
cumuls annuels, moyenne des 25 points (15 mailles GPCC), 1983–2020.

**Réseau de stations** : environ 100 stations dans le cadre 7–12,5° N / 10–4,5° O jusqu'en 2000
(12 à 22 dans les mailles des points), puis **2 à 7 stations de 2001 à 2020** (0 à 1 dans les
mailles des points) : le nord ivoirien n'est presque plus observé pendant et après la crise de
2002–2011. Après 2000, GPCC n'est qu'une interpolation de stations lointaines.

| Période | Stations (cadre) | Sen GPCC (p) | Sen CHIRPS (p) | Sen TAMSAT (p) | r GPCC–CHIRPS / GPCC–TAMSAT |
|---|---|---|---|---|---|
| 1983–2000 | 91 | **+124 mm / déc (0,02)** | **+137 (0,004)** | **+75 (0,008)** | 0,86 / 0,50 |
| 2001–2020 | 4 | +137 (0,07) | +56 (0,14) | +21 (0,58) | 0,74 / 0,42 |
| 1983–2020 | | +47 (0,05) | +36 (0,01) | +26 (0,02) | 0,76 / 0,43 |

Pluie moyenne 1983–2000 : GPCC 1 190 mm, CHIRPS 1 230 mm (+3 %), TAMSAT 1 171 mm (−2 %).
Rapport CHIRPS / GPCC stable dans le temps (p = 0,98). Tant que les pluviomètres existent, les
trois produits montrent la même hausse. CHIRPS intègre une partie des mêmes stations (r = 0,86 :
pas totalement indépendants) ; TAMSAT, calé une fois pour toutes, ne dépend pas de l'évolution
du réseau et confirme la hausse : celle-ci n'est donc pas un artefact de la disparition des
stations après 2000.

## 9. Sensibilité à l'année de départ (`analyse_saison/sensibilite_annee_depart.txt`)

| Départ (fin 2024) | Pluie annuelle CHIRPS | TAMSAT | Pluie de saison CHIRPS | TAMSAT |
|---|---|---|---|---|
| 1983 | +35 (0,01) | +26 (0,003) | +31 (0,05) | +28 (0,01) |
| 1986 | +28 (0,07) | +22 (0,02) | +21 (0,25) | +24 (0,05) |
| 1990 | +22 (0,31) | +19 (0,11) | +8 (0,67) | +24 (0,16) |
| 1995 | +18 (0,48) | +22 (0,14) | +8 (0,80) | +27 (0,19) |
| 2000 | +41 (0,15) | +26 (0,23) | +34 (0,39) | +33 (0,29) |

Moyennes décennales (pluie annuelle) — CHIRPS : 1 150 (1980s), 1 278, 1 240, 1 277, 1 302 mm ;
TAMSAT : 1 127, 1 197, 1 214, 1 245, 1 233 mm.

La pente reste positive quel que soit le départ, mais **n'est significative que si la série
commence dans les années 1980**, décennie la plus sèche. La « hausse » est d'abord une
**reprise des pluies après la sécheresse des années 1980** (+ 7 à 11 % entre les années 1980 et
les décennies suivantes), suivie d'une stabilité ou d'une légère hausse non significative.

## 10. Fenêtres de semis CHIRPS vs TAMSAT (`fenetres_tamsat.py`, figure 10)

Mêmes règles que la page (réussite lissée sur 15 j, fenêtre = plus longue période où réussite
≥ 80 % et démarrage atteint ≥ 80 %). Moyenne régionale, profil standard (20 mm / 3 j) :

| Culture | CHIRPS | TAMSAT | Réussite max CHIRPS / TAMSAT |
|---|---|---|---|
| Maïs (100 j) | 24/05 → 31/07 | 20/05 → 04/08 | 93 / 99 % |
| Riz pluvial (110 j) | 24/05 → 18/07 | 20/05 → 24/07 | 94 / 99 % |
| Coton (150 j) | 24/05 → 06/06 | 20/05 → 14/06 | 88 / 99 % |

- À l'échelle régionale, les fenêtres concordent : début à ± 4 j, fin 4 à 8 j plus tard avec
  TAMSAT. TAMSAT est plus optimiste (6 à 8 points de réussite en plus en moyenne) parce qu'il
  produit moins de pauses sèches (§ 6). **CHIRPS est donc le choix prudent** ; la page le garde.
- Par point, les écarts médians restent faibles (début −6 à +10 j, fin +3 à +12 j) mais les
  extrêmes atteignent 50 à 110 j. Deux causes :
  1. **la règle** : avec l'ancienne règle (plus longue période continue ≥ 80 %), un creux bref
     de la réussite coupait la fenêtre et la règle retenait un segment court ;
  2. **un vrai désaccord entre produits** : à certains points (P3, P26, P30, P34, P36 pour le
     maïs ; coton au sud), la réussite CHIRPS descend à 55–75 % en juin, alors que TAMSAT reste
     au-dessus de 80 %. CHIRPS y donne plus de pauses sèches de juin.
- **Règle corrigée** (page et `fenetres_tamsat.py`, identiques sur les 312 cas testés) : deux
  périodes à 80 % séparées par un creux de 15 j au plus (largeur du lissage) où la réussite reste
  ≥ 75 % sont fusionnées ; la plus longue est conseillée ; les autres périodes sont affichées
  (bande claire, texte « autre période ») ; la page signale la valeur minimale de réussite à
  l'intérieur de la fenêtre. Variantes testées : creux 7, 10, 15, 20, 30 j ; tolérance 5 ou
  10 points. Les écarts extrêmes changent peu (maïs standard, points à > 15 j d'écart : 11 avec
  l'ancienne règle, 7 avec la règle retenue, 4 avec 30 j / 10 points, jugée trop permissive) :
  l'essentiel des écarts restants vient du désaccord entre produits, pas de la règle.
- **Contrôle TAMSAT affiché** : la fenêtre TAMSAT (même règle) est rangée dans
  `donnees_app.json`. Quand ses bornes diffèrent de plus de 15 j de celles de CHIRPS, ou quand
  seul CHIRPS atteint 80 %, la page affiche « fenêtre incertaine » avec la fenêtre TAMSAT ; quand
  seul TAMSAT atteint 80 %, elle l'indique sous la période la moins risquée. Points concernés
  (sur 25, les deux cas) : maïs 7 / 7 / 5 / 4, riz 7 / 8 / 5 / 6, coton 9 / 9 / 11 / 3 (profils
  précoce / standard / prudent / très prudent). Zone : aucun.
- Coton prudent / très prudent : fenêtre ≥ 80 % à 12–15 points sur 25 (prudent) et 2–3 sur 25
  (très prudent) dans les deux produits ; pas de recommandation fiable pour ces profils.

## 11. Bilan de robustesse

- **Robuste** (CHIRPS, TAMSAT, GPCC tant qu'il a des stations ; tests stricts) : **reprise des
  pluies depuis les années 1980** (pluie annuelle +7 à +11 % entre les années 1980 et la période
  1990–2024 ; tendance 1983–2024 de +26 à +35 mm / décennie, significative) ; climatologie des
  dates (démarrage début mai, fin vers le 20/11, ≈ 200 j) ; gradient nord-sud ; pas
  d'allongement des pauses sèches.
- **Robuste à l'échelle régionale** : fenêtres de semis maïs et riz (bornes à ± 4–8 j entre
  CHIRPS et TAMSAT, CHIRPS plus prudent). Par point : incertaines à 7–9 points sur 25 (profil
  standard), signalées sur la page.
- **À formuler avec prudence** : la hausse ne se poursuit pas de façon significative après 1990 ;
  ne pas la présenter comme une tendance continue ni l'extrapoler.
- **Indication, non démontrée** : recul de la fin de saison (+0,7 à +1,4 j / décennie, même
  sens dans les deux produits, jamais significatif à l'échelle régionale).
- **Non robuste** : tendance du démarrage ; démarrage d'une année donnée ; niveau absolu des
  pauses et des jours de pluie (dépend du produit).

## 12. Non validé
- Calendriers de semis non comparés à des observations de terrain ou à des enquêtes paysannes.
- CHIRPS non comparé à des pluviomètres de la zone (Boundiali, Odienné, Tengréla).
