# Phase 2 — Revue de littérature (8 décembre 2026)

*Cadrage validé : robustesse des indicateurs saisonniers (phase 1). Recherches : Consensus
(résumés lus) et API Crossref (DOI, année, revue, notices d'éditeur). **Scite n'a pas pu être
utilisé** (quota mensuel atteint, retour le 1er janvier 2027) : les rétractions ont été cherchées
seulement dans les métadonnées Crossref (champs `updated-by` / `relation`). Refaire un passage Scite
(`verify_papers`) sur la liste finale avant soumission.*

*Colonne « Lu » : R = résumé lu ; M = métadonnées vérifiées seulement (titre, revue, année, DOI).
Lire au moins le résumé des références M avant de les citer pour une affirmation précise.*

*Fichiers de vérification : `crossref_resultats*.tsv` (sortie brute de `verifier_references.py`).*

## 1. Tableau de synthèse (44 références)

### A. Produits de pluie et leur validation en Afrique de l'Ouest
| # | Référence | DOI | Terrain | Données / méthode | Résultat clé | Usage dans l'article | Lu |
|---|---|---|---|---|---|---|---|
| 1 | Funk et al. 2015, *Sci. Data* | 10.1038/sdata.2015.66 | Quasi-global | CHIRPS : climatologie + IR + stations | Description de CHIRPS v2 | Produit principal | M |
| 2 | Maidment et al. 2017, *Sci. Data* | 10.1038/sdata.2017.63 | Afrique | TAMSAT v3, journalier 1983– | Série homogène, calage fixe | Second produit ; **erratum publié** (le consulter) | M |
| 3 | Dinku et al. 2018, *Q. J. R. Meteorol. Soc.* | 10.1002/qj.3244 | Afrique de l'Est, ~1 200 stations | CHIRP, CHIRPS, ARC2, TAMSAT | CHIRPS meilleur en décadaire/mensuel, TAMSAT meilleur en journalier | Choix de CHIRPS, rôle de TAMSAT | R |
| 4 | Satgé et al. 2020, *J. Hydrol.* | 10.1016/j.jhydrol.2019.124412 | Afrique de l'Ouest | 23 produits vs pluviomètres, 2000–2003 | CHIRPS meilleur en mensuel ; réanalyses faibles en journalier | Les produits de modèle sont médiocres au pas journalier | R |
| 5 | Garba et al. 2023, *Theor. Appl. Climatol.* | 10.1007/s00704-023-04593-z | Burkina Faso | 7 produits, 2001–2014 | Zone soudanienne : sous-estimation de 2 à 9 % ; TAMSAT meilleur au pas journalier | Voisin climatique de notre zone | R |
| 6 | Dubache et al. 2026, *Q. J. R. Meteorol. Soc.* | 10.1002/qj.70120 | Bénin, 49 stations | TAMSAT v3.1, CHIRPS v2/v3 | TAMSAT et CHIRPSv3 meilleurs dans le nord sec | Récent, appuie TAMSAT v3.1 | R |
| 7 | Bagiliko et al. 2025, *Theor. Appl. Climatol.* | 10.1007/s00704-025-05462-7 | Ghana (dont le nord), Zambie | 8 produits, point-pixel | Produits intégrant des stations meilleurs ; aucun optimal partout | Le choix dépend de l'usage | R |
| 8 | Macharia et al. 2022, *J. Hydrometeorol.* | 10.1175/jhm-d-21-0161.1 | Afrique (TAHMO, 596 stations) | CHIRPS, TAMSAT, GSMaP | Biais saisonniers notables pour tous | Incertitudes des produits | R |
| 9 | Atiah et al. 2020, *Atmosphere* | 10.3390/atmos11080859 | Ghana | Validation vs grille de stations | Les produits restituent démarrage, fin et séquences sèches | Appui à l'usage de CHIRPS pour la saison | R |
| 10 | Houngnibo et al. 2023, *Front. Clim.* | 10.3389/fclim.2023.1185754 | Afrique de l'Ouest, 1 202 mailles | 9 produits, 2001–2015 | TAMSAT v3.1 recommandé pour la variabilité de long terme | **Appuie TAMSAT pour les tendances** | R |
| 11 | Kouakou et al. 2023, *J. Hydrol. Reg. Stud.* | 10.1016/j.ejrh.2023.101409 | Afrique de l'Ouest et centrale | 15 produits, modèle GR2M | CHIRPS le plus efficace ; GPCC parmi les cinq meilleurs | Appui à CHIRPS et GPCC | R |
| 12 | Le Coz & van de Giesen 2020, *J. Hydrometeorol.* | 10.1175/jhm-d-18-0256.1 | Afrique subsaharienne | Revue comparative des produits | Synthèse des forces et faiblesses | Cadre général | M |
| 13 | Sun et al. 2018, *Rev. Geophys.* | 10.1002/2017rg000574 | Monde | Revue des jeux de précipitations | Écarts entre produits importants | Cadre général | M |
| 14 | Schneider et al. 2014, *Theor. Appl. Climatol.* | 10.1007/s00704-013-0860-x | Monde | GPCC, contrôle qualité des stations | Description de GPCC | Produit de vérification | M |
| 15 | Becker et al. 2013, *Earth Syst. Sci. Data* | 10.5194/essd-5-71-2013 | Monde | Produits GPCC, nombre de stations | Variable « numgauge » | Effondrement du réseau après 2000 | M |
| 16 | Hersbach et al. 2020, *Q. J. R. Meteorol. Soc.* | 10.1002/qj.3803 | Monde | ERA5 | Réanalyse de référence | À citer si l'on évoque les produits de modèle | M |

### B. Démarrage, fin de saison et définitions
| # | Référence | DOI | Terrain | Données / méthode | Résultat clé | Usage | Lu |
|---|---|---|---|---|---|---|---|
| 17 | Sivakumar 1988, *Agric. For. Meteorol.* | 10.1016/0168-1923(88)90039-1 | Sahel, zone soudanienne | Pluies journalières | Définition agronomique du démarrage | **Notre définition** | M |
| 18 | Stern et al. 1981, *J. Climatol.* | 10.1002/joc.3370010107 | Afrique de l'Ouest | Pluies journalières | Démarrage des pluies, approche probabiliste | Fondement des définitions | M |
| 19 | Dodd & Jolliffe 2001, *Int. J. Climatol.* | 10.1002/joc.640 | Afrique de l'Ouest semi-aride | Détection précoce du démarrage | Règles de détection | Définitions | M |
| 20 | Ati et al. 2002, *Int. J. Climatol.* | 10.1002/joc.712 | Nord du Nigeria | Comparaison de méthodes | Les méthodes donnent des dates différentes | **Dépendance à la définition** | M |
| 21 | Fitzpatrick et al. 2015, *J. Climate* | 10.1175/jcli-d-15-0265.1 | Afrique de l'Ouest | Comparaison de définitions | Désaccord entre définitions | Dépendance à la définition | M |
| 22 | Kouadio et al. 2026, *Front. Clim.* | 10.3389/fclim.2026.1793665 | Lamto, Côte d'Ivoire (bimodal) | 4 définitions, 1964–2023 | Écart de 32 j entre définitions ; pas de tendance significative | **Voisin ivoirien direct** | R |
| 23 | Dunning et al. 2016, *J. Geophys. Res. Atmos.* | 10.1002/2016jd025428 | Afrique | Méthode objective, 5 jeux d'observation + ERA-Interim | Bon accord entre produits satellitaires ; biais de la réanalyse | **Comparaison multi-produits du démarrage** | R |
| 24 | Bombardi et al. 2019, *Int. J. Climatol.* | 10.1002/joc.6264 | Moussons | Revue | Détection et prévisibilité du démarrage et du retrait | Revue des méthodes | M |
| 25 | Laux et al. 2008, *Int. J. Climatol.* | 10.1002/joc.1542 | Afrique de l'Ouest | Démarrage régional | Prévision du démarrage | Définitions régionales | M |
| 26 | Boyard-Micheau et al. 2013, *J. Climate* | 10.1175/jcli-d-12-00730.1 | Afrique | Démarrage régional multivarié | Le démarrage local est bruité, le régional plus cohérent | Explique notre faible accord interannuel du démarrage | M |
| 27 | Omotosho et al. 2000, *Int. J. Climatol.* | 10.1002/1097-0088(20000630)20:8<865::aid-joc505>3.0.co;2-r | Afrique de l'Ouest | Prévision du démarrage et de la fin | Définitions alternatives | Définitions | M |
| 28 | Mendes et al. 2025, *Theor. Appl. Climatol.* | 10.1007/s00704-025-05471-6 | Afrique de l'Ouest, Guinée-Bissau | CHIRPS 1981–2020, démarrage agronomique + fin par bilan hydrique | Tendances significatives rares ; écart-type du démarrage 4 à 55 j | **Étude la plus proche par la méthode** | R |
| 29 | Liebmann et al. 2012, *J. Climate* | 10.1175/jcli-d-11-00157.1 | Afrique | Saisonnalité | Régimes uni- et bimodaux | Classe de milieux (unimodal) | M |
| 30 | Amekudzi et al. 2015, *Climate* | 10.3390/cli3020416 | Ghana | Démarrage, fin, longueur par zone | Variabilité selon les zones | Voisin (nord du Ghana) | M |

### C. Tendances des pluies en Afrique de l'Ouest et en Côte d'Ivoire
| # | Référence | DOI | Terrain | Données / méthode | Résultat clé | Usage | Lu |
|---|---|---|---|---|---|---|---|
| 31 | Nicholson 2005, *J. Arid Environ.* | 10.1016/j.jaridenv.2005.03.004 | Sahel | Stations | Question de la « reprise » des pluies | Notre reprise après les années 1980 | M |
| 32 | Lebel & Ali 2009, *J. Hydrol.* | 10.1016/j.jhydrol.2008.11.030 | Sahel central et occidental | Stations 1990–2007 | Reprise partielle, contrastes ouest-est | Reprise | M |
| 33 | Nicholson et al. 2018, *Int. J. Climatol.* | 10.1002/joc.5530 | Afrique de l'Ouest | Série de 161 ans | Évaluation de la reprise et du changement | **Revue cible** ; reprise | M |
| 34 | Sanogo et al. 2015, *Int. J. Climatol.* | 10.1002/joc.4309 | Afrique de l'Ouest | Stations | Caractéristiques de la reprise récente | **Revue cible** ; reprise | M |
| 35 | Panthou et al. 2014, *Int. J. Climatol.* | 10.1002/joc.3984 | Sahel central | Stations | Intensification des extrêmes | Intensité ; **revue cible** | M |
| 36 | Taylor et al. 2017, *Nature* | 10.1038/nature22069 | Sahel | Satellite 1982– | Fréquence des orages extrêmes triplée | Contexte | M |
| 37 | Biasutti 2019, *WIREs Clim. Change* | 10.1002/wcc.591 | Sahel | Revue | Tendances, processus, causes | Contexte | M |
| 38 | Maidment et al. 2015, *Geophys. Res. Lett.* | 10.1002/2015gl065765 | Afrique | Plusieurs produits + modèles | Les tendances observées diffèrent selon les jeux de données | **Appui central : tendances dépendantes du produit** | M |
| 39 | Gautier et al. 1998, *Hydrol. Sci. J.* | 10.1080/02626669809492187 | Afrique de l'Ouest non sahélienne | Stations 1950–1989 | Rupture vers 1970, baisse des pluies | Contexte historique | M |
| 40 | Konaté et al. 2023, *Hydrology* | 10.3390/hydrology10050104 | **Côte d'Ivoire, réseau SODEXAM** | Stations 1961–2015 | Nord : passage humide → sec en 1982 ; **plus de jours de pluie, séquences sèches plus courtes** dans la période sèche | **Seule étude ivoirienne sur stations** ; à confronter | R |
| 41 | Dekoula et al. 2019, *J. Appl. Biosci.* | 10.4314/jab.v130i1.7 | **Boundiali, Korhogo, Ouangolodougou** | Stations 1951–2000 et 2011–2016 | Baisse des cumuls, fin plus précoce, saison raccourcie ; ruptures 1968–1979 | **Dans notre zone**, période antérieure | R |
| 42 | Timité et al. 2022, *Sustainability* | 10.3390/su141610410 | Zone soudanienne de Côte d'Ivoire | Stations 1987–2018 + enquête (287 agriculteurs) | **Retour à des conditions plus humides depuis 2008** | **Concorde avec notre reprise** | R |
| 43 | Soro et al. 2016, *Climate* | 10.3390/cli4030037 | Côte d'Ivoire | Pluies infra-journalières et journalières | Tendances des extrêmes | Contexte national | M |

### D. Méthodes statistiques
| # | Référence | DOI | Usage | Lu |
|---|---|---|---|---|
| 44 | Mann 1945, *Econometrica* ; Sen 1968, *J. Am. Stat. Assoc.* ; Pettitt 1979, *Appl. Stat.* | 10.2307/1907187 ; 10.1080/01621459.1968.10480934 ; 10.2307/2346729 | Mann-Kendall, pente de Sen, rupture | M |
| 45 | Hamed & Rao 1998, *J. Hydrol.* ; Yue & Wang 2004, *Water Resour. Manage.* | 10.1016/s0022-1694(97)00125-x ; 10.1023/b:warm.0000043140.61082.60 | Mann-Kendall modifié | M |
| 46 | Wilks 2016, *Bull. Am. Meteorol. Soc.* ; Benjamini & Hochberg 1995, *J. R. Stat. Soc. B* ; Livezey & Chen 1983, *Mon. Weather Rev.* | 10.1175/bams-d-15-00267.1 ; 10.1111/j.2517-6161.1995.tb02031.x ; 10.1175/1520-0493(1983)111<0046:sfsaid>2.0.co;2 | FDR, significativité de champ — **Wilks 2016 est la citation clé** contre les « points significatifs » isolés | M |
| 47 | Schmidli et al. 2006, *Int. J. Climatol.* ; Gudmundsson et al. 2012, *Hydrol. Earth Syst. Sci.* | 10.1002/joc.1287 ; 10.5194/hess-16-3383-2012 | LOCI et quantile mapping (correction meteoblue tentée) | M |

### E. Modèles, ETo et sol
| # | Référence | DOI | Usage | Lu |
|---|---|---|---|---|
| 48 | Dai 2006, *J. Climate* ; Stephens et al. 2010, *J. Geophys. Res.* | 10.1175/jcli3884.1 ; 10.1029/2010jd014532 | **Biais de « bruine » des modèles** (trop de petites pluies) : explique le biais meteoblue | M |
| 49 | Allen et al. 1998, FAO Irrigation and Drainage Paper 56 | pas de DOI (ouvrage FAO, ISBN 92-5-104219-5) | ETo Penman-Monteith | — |
| 50 | Sparks 2018, *J. Open Source Softw.* ; White et al. 2008, *Agric. For. Meteorol.* | 10.21105/joss.01035 ; 10.1016/j.agrformet.2008.05.017 | NASA POWER et sa validation | M |
| 51 | Poggio et al. 2021, *SOIL* ; Saxton & Rawls 2006, *Soil Sci. Soc. Am. J.* | 10.5194/soil-7-217-2021 ; 10.2136/sssaj2005.0117 | Réserve utile | M |

### F. Semis et services climatiques
| # | Référence | DOI | Usage | Lu |
|---|---|---|---|---|
| 52 | Marteau et al. 2011, *Agric. For. Meteorol.* | 10.1016/j.agrformet.2011.05.018 | Stratégies paysannes de semis | M |
| 53 | Agoungbome et al. 2023, *Agronomy* | 10.3390/agronomy13010167 | Fenêtres de semis optimales, Afrique de l'Ouest soudanienne | R (pour l'article Marahoué) |
| 54 | Sultan et al. 2005, *Agric. For. Meteorol.* | 10.1016/j.agrformet.2004.08.005 | Impacts agricoles de la mousson | M |
| 55 | Hansen et al. 2019, *Front. Sustain. Food Syst.* | 10.3389/fsufs.2019.00021 | Services climatiques pour les agriculteurs africains | M |
| 56 | Washington et al. 2006, *Bull. Am. Meteorol. Soc.* ; Dinku 2019 (chapitre, Elsevier) | 10.1175/bams-87-10-1355 ; 10.1016/b978-0-12-815998-9.00007-5 | **Déclin des réseaux d'observation en Afrique** | M |

*(Le tableau regroupe parfois deux ou trois références par ligne : 56 lignes, environ 70 références
au total ; l'article en retiendra 40 à 50.)*

## 2. Le gap (trois lignes)

Les études agro-climatiques ouest-africaines, y compris dans le nord ivoirien, calculent démarrage,
fin, pauses et cumuls avec un seul produit et une seule définition, et publient des tendances
significatives en un point, alors que les produits divergent (Maidment et al. 2015 ; Dunning et al.
2016) et que le réseau de stations s'est effondré. Aucune n'a testé quels paramètres et quelles
tendances survivent au changement de produit, de définition, de période et aux tests de champ —
ni ne s'est servie de ce tri pour construire un conseil de semis.

## 3. Noyau de citations obligatoires

Sivakumar 1988 ; Stern et al. 1981 ; Funk et al. 2015 ; Maidment et al. 2017 ; Dinku et al. 2018 ;
Dunning et al. 2016 ; Fitzpatrick et al. 2015 ; Nicholson 2005 ou Nicholson et al. 2018 ;
Lebel & Ali 2009 ; Maidment et al. 2015 ; Hamed & Rao 1998 ; Wilks 2016 ; Allen et al. 1998 ;
Poggio et al. 2021 ; Konaté et al. 2023 (seule étude ivoirienne sur stations).

## 4. Travaux récents de la revue cible

La revue n'est pas encore choisie (phase 4). Si *International Journal of Climatology* est retenue,
dialoguer avec : Nicholson et al. 2018 ; Sanogo et al. 2015 ; Bombardi et al. 2019 ;
Panthou et al. 2014 (articles de 2014 à 2019 : chercher en phase 4 des articles de 2023–2026 de la
revue sur le démarrage ou les produits de pluie en Afrique de l'Ouest). Si une revue Elsevier
(*J. Hydrol. Reg. Stud.*) : Kouakou et al. 2023.

## 5. Points d'alerte

1. **Contradictions avec la littérature locale, à discuter de front :**
   - Konaté et al. 2023 (stations SODEXAM) parlent, pour toute la Côte d'Ivoire, de séquences
     sèches « de plus en plus fréquentes et longues » ; nos deux produits ne montrent **pas**
     d'allongement des pauses dans le nord-ouest depuis 1983. Leur série commence en 1961 (avant
     la sécheresse) et leur rupture du nord est en 1982 : les périodes ne sont pas les mêmes.
   - Dekoula et al. 2019 (Boundiali, Korhogo) trouvent une baisse des cumuls et une fin plus
     précoce, mais sur **1951–2000** : c'est la phase descendante, avant notre reprise. Les deux
     résultats sont compatibles si on les présente ensemble (baisse jusqu'aux années 1980, reprise
     ensuite).
   - Camara et al. 2025 (Bounkani, nord-est, CHIRPS 1981–2020) annoncent une **baisse** de 100 mm
     et un démarrage plus tardif de 30 jours. Contradictoire avec notre zone. Revue de faible niveau
     (*Int. J. Adv. Res.*, souvent jugée douteuse) : ne pas s'appuyer dessus, mais un relecteur
     ivoirien peut la connaître ; la différence de région et de méthode (comparaison de deux
     décennies, sans test) suffit à l'expliquer.
   - Kpan et al. 2026 (Korhogo, station) : rupture en 2000, baisse en 2002–2011 puis reprise
     (1 506 mm en 2012–2021). Compatible avec nos décennies ; revue de faible niveau.
2. **Concordances utiles** : Timité et al. 2022 (retour à des conditions plus humides depuis 2008
   dans la zone soudanienne ivoirienne) ; Houngnibo et al. 2023 (TAMSAT v3.1 recommandé pour les
   tendances) ; Mendes et al. 2025 (tendances du démarrage rarement significatives avec CHIRPS).
3. **Revues de faible niveau ou douteuses repérées** : *Int. J. Adv. Res.* (Camara 2025),
   *World J. Adv. Res. Rev.* (Traoré 2025), *J. Basic Appl. Res. Int.* (Kpan 2026),
   *European Scientific Journal* (Dekoula 2018), *Atmos. Clim. Sci.* (Tano 2023). À éviter ou à
   citer seulement pour reconnaître l'existence de résultats locaux.
4. **Maidment et al. 2017 a un erratum** : le lire pour vérifier qu'il ne touche pas ce que nous
   citons.
5. **Scite indisponible** : vérification des rétractions incomplète (voir l'en-tête).
6. **meteoblue** : trois recherches Crossref (« meteoblue precipitation evaluation », etc.) n'ont
   trouvé aucune évaluation publiée des pluies meteoblue (seulement un résumé de congrès EMS 2024
   sur leur modèle urbain). Recherche limitée : à refaire avec Scite ou Google Scholar. Si cela se
   confirme, notre comparaison serait la première publiée, ce qui rend la question de la licence
   (phase 1, question 2) plus importante.
