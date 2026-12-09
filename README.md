# Saison des pluies et dates de semis — nord-ouest de la Côte d'Ivoire

Page web : https://vamihermann17-pixel.github.io/semis-nord-ouest/ — archive Zenodo : https://doi.org/10.5281/zenodo.25014096

Paramètres agro-climatiques saisonniers et calendrier de semis sur **25 points** du nord-ouest
ivoirien (Bagoué 9, Kabadougou 8, Folon 6, Poro 1, Worodougou 1 ; P8 et P9 juste au-delà de la
frontière malienne), **1983–2024** :

- démarrage et fin de la saison des pluies, longueur de la saison ;
- faux départs ;
- nombre de jours de pluie et quantité de pluie pendant la saison, intensité ;
- pauses pluviométriques (≥ 7, 10, 15 j) et plus longue pause ;
- contribution saisonnière (part de la pluie annuelle tombée pendant la saison) et régime mensuel ;
- probabilité de réussite d'un semis selon la date (maïs 100 j, riz pluvial 110 j, coton 150 j)
  et fenêtre de semis conseillée, pour quatre seuils de démarrage (15, 20, 25, 30 mm en 3 jours) ;
- tendances (Mann-Kendall, pente de Sen, rupture de Pettitt) et comparaison 1983–2003 / 2004–2024.

## Données
| Variable | Source |
|---|---|
| Pluie journalière | CHIRPS v2.0 (UCSB-CHC), régrillé 0,25° par TAMSAT, cellule de chaque point, 1983–2024 |
| ETo journalière | FAO-56 Penman-Monteith calculée avec NASA POWER (AG), 1984–2024 ; 1983 = climatologie journalière 1984–2024 du point (pas de rayonnement POWER avant 1984) |
| Sol | SoilGrids 2.0 (ISRIC) : sable, argile, carbone 0–100 cm ; eau utile par Saxton & Rawls (2006) |
| Limites | geoBoundaries ADM2 |

La pluie meteoblue n'est **pas** utilisée : voir [VALIDATION.md](VALIDATION.md).

## Configuration retenue (après analyse de sensibilité)
- Jour de pluie : ≥ 1 mm.
- Démarrage (Sivakumar 1988) : premier jour dès le 1er mars avec ≥ 20 mm en 3 jours, sans séquence
  sèche > 7 j dans les 30 jours suivants (seuil réglable dans la page : 15, 20, 25, 30 mm).
- Faux départ : pluie de démarrage suivie d'une séquence sèche > 7 j.
- Fin : bilan hydrique journalier, réserve utile SoilGrids de chaque point (118–131 mm),
  S = min(RU, max(0, S + P − ETo)) ; premier jour après le 1er septembre où S = 0.
- Pause : séquence de jours < 1 mm à l'intérieur de la saison, l'assèchement final exclu.
- Réussite d'un semis à la date d : pas de séquence sèche > 7 j dans les 30 j (levée) ni entre
  floraison − 14 j et + 7 j (maïs J+55, riz J+75, coton J+70), maturité avant la fin de saison.
  Probabilités sur 1983–2024, lissées sur 15 jours. Fenêtre conseillée : plus longue période où
  la réussite ≥ 80 % et où la saison a démarré dans ≥ 80 % des années.

## Scripts (`scripts/`, à lancer dans cet ordre)
| Script | Rôle | Sortie |
|---|---|---|
| `indicateurs_semis.py` | première analyse avec la pluie meteoblue brute (abandonnée) ; fournit la liste des points | `meteoblue_brut/` |
| `chirps_points.py` | extrait CHIRPS 1983–2024 aux 25 points (lectures HTTP partielles) | `chirps_25pts.csv` |
| `correction_pluie.py` | tentative de correction meteoblue par CHIRPS (LOCI + quantile mapping) et validation croisée | `VALIDATION_correction.txt`, `pluie_corrigee_25pts.csv` (local) |
| `sol_soilgrids.py` | réserve utile de chaque point | `sol_25pts.json` |
| `eto_power.py` | ETo FAO-56 avec NASA POWER | `eto_power_25pts.csv` |
| `comparer_eto.py` | comparaison ETo meteoblue / POWER (figure 7) | `VALIDATION_eto.txt` |
| `analyse_saison.py` | 13 paramètres saisonniers par point et par année, statistiques, tendances | `../analyse_saison/` |
| `figures_saison.py` | cartes et graphiques (figures 1 à 5) | `../analyse_saison/figures/` |
| `sensibilite_saison.py`, `figure_sensibilite.py` | 15 variantes de configuration (figure 6) | `../analyse_saison/sensibilite.*` |
| `preparer_app.py` | données de la page web | `../docs/donnees_app.json` |
| `tamsat_points.py`, `verifier_tamsat.py` | vérification avec TAMSAT v3.1 (figure 8) | `tamsat_25pts.csv`, `VALIDATION_tamsat.txt` |
| `verifier_gpcc.py` | vérification avec GPCC (pluviomètres seuls, 1983–2020, figure 9) | `VALIDATION_gpcc.txt` |
| `tendances_robustes.py` | Mann-Kendall modifié (Hamed-Rao), FDR, significativité de champ | `VALIDATION_tendances.txt` |
| `fenetres_tamsat.py` | fenêtres de semis recalculées avec TAMSAT (figure 10) ; à lancer avant `preparer_app.py`, qui en tire l’avertissement « fenêtre incertaine » de la page | `VALIDATION_fenetres.txt` |

Le fichier meteoblue d'origine (`Historique_journalier_25pts.csv`) n'est pas publié : son chemin se
règle par la variable d'environnement `SOURCE_HISTORIQUE`. `pluie_corrigee_25pts.csv` (ETo et pluie
meteoblue) reste aussi en local ; il ne sert qu'à la comparaison avec la pluie meteoblue brute.
Les résultats principaux n'utilisent que des données libres (CHIRPS, NASA POWER, SoilGrids).

Aperçu local de la page : `python -m http.server 8767 -d docs` puis http://localhost:8767.

## Mise à jour
Climatologie 1983–2024 fixe : pas de mise à jour automatique. Pour ajouter une année, prolonger
`ANNEES` dans `chirps_points.py` et `analyse_saison.py`, puis relancer les scripts.

## Limites
Paramètres des cultures issus de la littérature, non calés au champ ; mailles de 0,25° (≈ 28 km) ;
ETo POWER à maille grossière (0,5°) et 1983 en climatologie ; fin de saison sensible à la réserve utile
(± 50 % → −17 à +14 j) ; tendance du démarrage dépendante du seuil et du produit de pluie ;
recul de la fin de saison non significatif à l'échelle régionale (TAMSAT, tests de champ).
Seule la hausse des pluies est confirmée (CHIRPS, TAMSAT, GPCC) ; c'est surtout une reprise après les
années 1980 sèches, non significative si la série commence après 1990 (VALIDATION.md, § 8–10).
GPCC n'a presque plus de stations dans le nord ivoirien après 2000.
