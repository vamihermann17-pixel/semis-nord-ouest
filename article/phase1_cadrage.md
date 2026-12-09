# Phase 1 — Cadrage : paramètres saisonniers et dates de semis, nord-ouest de la Côte d'Ivoire (8 décembre 2026)

*Cadrage « robustesse des indicateurs » validé par l'auteur le 8 décembre 2026 (questions 2 à 4
de la section 8 encore ouvertes). Tous les chiffres viennent de `VALIDATION.md` et
`analyse_saison/` ; aucun n'est produit pour l'article.*

## 0. Distinction avec l'article Marahoué (Climate Services)

L'article sur la Marahoué porte sur **la prévisibilité du succès d'un semis** (bilan hydrique par
culture, état initial du sol, prévisions ECMWF), dans une **zone bimodale**, avec TAMSAT sur
2005–2024. Le présent article porte sur **la fiabilité des indicateurs saisonniers et de leurs
tendances quand les données sont rares**, dans une **zone unimodale** (savane soudanienne), sur
1983–2024. Pas de chevauchement de question, de terrain ni de résultat. Le texte ne doit
reprendre aucun passage de l'article Marahoué (méthodes communes — Sivakumar, FAO-56, SoilGrids —
à reformuler et à citer).

## 1. Verrou scientifique

Les études agro-climatiques en Afrique de l'Ouest calculent les paramètres de la saison des pluies
(démarrage, fin, faux départs, pauses sèches, cumul) et leurs tendances avec **un seul produit de
pluie** et **une seule définition**, puis publient les tendances significatives en un point. Trois
hypothèses implicites sont rarement testées :

1. **Le produit ne change pas la conclusion.** Or les produits diffèrent par construction : les
   données de modèles météorologiques diffusées commercialement (ici meteoblue) ont un biais de
   « bruine » qui fait disparaître les pauses et les faux départs (157 jours de pluie par an contre
   109 pour CHIRPS), et peuvent dériver dans le temps (−48 mm / décennie contre +35 pour CHIRPS).
2. **On peut vérifier avec les pluviomètres.** Or le réseau s'est effondré dans le nord ivoirien
   après 2000 (environ 100 stations GPCC dans le cadre jusqu'en 2000, 2 à 7 de 2001 à 2020) : ni
   les produits satellitaires ni les produits de stations ne sont ancrés localement sur la moitié
   de la période.
3. **Une tendance significative en un point est un résultat.** Or, avec 25 points voisins,
   13 paramètres et des seuils arbitraires, beaucoup de « tendances » ne survivent ni à la
   correction des tests multiples, ni au changement de seuil, ni au changement de produit, ni au
   changement d'année de départ.

## 2. Contribution revendiquée (une phrase)

> We propose a multi-source robustness framework that classifies seasonal rainfall parameters and
> their trends as robust, indicative or unreliable — by confronting two independent satellite
> products, a gauge-only product while gauges exist, a weather-model dataset, two
> evapotranspiration sources, fifteen definition variants and field-significance tests — and we
> derive crop sowing windows from the robust parameters only, for a Sudanian savanna where the
> rain-gauge network collapsed after 2000 (northwestern Côte d'Ivoire, 1983–2024).

## 3. Classe de milieux

**Savanes soudaniennes unimodales d'Afrique de l'Ouest à réseau pluviométrique lacunaire ou
interrompu** : nord de la Côte d'Ivoire, sud du Mali, ouest du Burkina Faso, nord du Ghana et de la
Guinée. Plus largement, toute région agricole où l'observation au sol s'est dégradée (conflits,
crises institutionnelles) et où l'on s'appuie sur des produits grillés ou des données de modèles
commerciaux : Sahel central, Soudan du Sud, nord du Mozambique, Haïti.

Ce qu'un lecteur d'ailleurs en retire : une procédure de tri des indicateurs applicable à tout
produit et toute région, et la démonstration chiffrée des pièges (biais de bruine, dérive d'un
modèle, effet de l'année de départ, dépendance au seuil).

## 4. Type d'article et revue provisoire

**Research article.** Revue provisoire à confirmer en phase 4 :
- *International Journal of Climatology* (Wiley, RMetS) — cœur du sujet (indicateurs, produits,
  tendances), mais hors Elsevier ;
- *Climate Services* (Elsevier) — adapté à l'application et aux calendriers, mais l'article
  Marahoué y est déjà destiné : deux soumissions proches en même temps dans la même revue sont à
  éviter ;
- *Journal of Hydrology: Regional Studies* ou *Climate Risk Management* (Elsevier) comme replis.

## 5. Questions de recherche (structure des Résultats)

1. **Climatologie de la saison** (CHIRPS, ETo NASA POWER, RU SoilGrids, 25 points) : démarrage
   médian 02/05, fin 20/11, ≈ 200 j, 1 144 mm en saison (91 % de l'annuel), gradient nord-sud du
   démarrage (11/04 au sud à 22/05 au nord).
2. **Dépendance au produit** : quels paramètres changent entre meteoblue, CHIRPS, TAMSAT et GPCC ?
   (dates moyennes et cumuls stables ; pauses et jours de pluie dépendants du produit ; démarrage
   d'une année donnée peu concordant entre produits, r = 0,36 ; meteoblue rejeté).
3. **Tendances et robustesse** : 15 variantes, Mann-Kendall modifié, FDR, significativité de champ,
   année de départ. Seule la **reprise des pluies depuis les années 1980** est robuste (+26 à
   +35 mm / décennie sur 1983–2024, confirmée par GPCC tant qu'il a des stations) ; elle n'est plus
   significative si la série commence après 1990. Recul de la fin de saison : indication.
   Tendance du démarrage : non fiable (−2 à +5 j / décennie selon le seuil).
4. **Fenêtres de semis** (maïs, riz pluvial, coton) tirées des seuls paramètres robustes, et
   application web ouverte.

## 6. Données (toutes ouvertes sauf meteoblue)

| Donnée | Source | Rôle |
|---|---|---|
| Pluie journalière 0,25° | CHIRPS v2.0 (régrillé par TAMSAT), 1983–2024 | Analyse principale |
| Pluie journalière 0,25° | TAMSAT v3.1, 1983–2024 | Second produit indépendant |
| Pluie mensuelle 0,5° + nb de stations | GPCC Full Data Monthly v2022, 1983–2020 | Vérification par pluviomètres |
| Pluie et ETo journalières | meteoblue (historique, licence) | Contre-exemple de produit de modèle |
| Météo journalière | NASA POWER (AG), 1984–2024 | ETo FAO-56 |
| Sol | SoilGrids 2.0 + Saxton & Rawls (2006) | Réserve utile par point |
| Limites | geoBoundaries ADM2 | Cartes |

## 7. Limites à déclarer d'emblée

Pas de pluviomètre ni d'enquête de terrain ; CHIRPS et TAMSAT partagent l'infrarouge Meteosat ;
paramètres des cultures tirés de la littérature ; fin de saison sensible à la réserve utile
(±50 % → −17 à +14 j) ; 1983 en ETo climatologique (pas de rayonnement POWER avant 1984).

## 8. Questions à l'auteur avant la phase 2

1. Le cadrage « robustesse des indicateurs » (contribution méthodologique) vous convient-il, ou
   préférez-vous un article centré sur les calendriers de semis et l'application ?
2. La licence meteoblue autorise-t-elle à **publier des résultats nommant meteoblue** (biais,
   dérive) ? Sinon, l'article parlera d'« un jeu de données commercial issu d'un modèle
   météorologique », sans le nommer.
3. Avez-vous déjà publié ou soumis un travail sur le nord-ouest ivoirien avec ces données ?
4. Revue : acceptez-vous une revue hors Elsevier (*International Journal of Climatology*) ?
