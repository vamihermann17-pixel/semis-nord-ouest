# Draft — Section 4 (Results)

*Working draft for author review, 9 December 2026. Every value comes from the project outputs
(`analyse_saison/resume_saison.json`, `verification_tamsat.json`, `tendances_robustes.json`,
`sensibilite.json`, `sensibilite_annee_depart.txt`, `fenetres_chirps_tamsat.json`,
`scripts/VALIDATION_*.txt`, `VALIDATION.md`). No interpretation is given here; it is left to the
Discussion. Dates are reported as day and month; trends are Sen slopes per decade with
Mann–Kendall p-values.*

*Figure numbering follows Sections 2–3 (Fig. 1 location map, Fig. 2 workflow).*

---

## 4. Results

### 4.1 Weather-model rainfall and ETo

The weather-model rainfall differed from CHIRPS in frequency, intensity and trend (Fig. 3). Over
1991–2020 it produced 157 rainy days per year against 109 in CHIRPS, and 8 days of at least 20 mm
against 16. Within the season, it gave 137 rainy days against 87 and 0.7 dry spells of at least
7 days against 1.7 (1983–2024 regional means). Interannual correlation with CHIRPS was 0.37 for
annual rainfall, 0.23 for seasonal rainy days and 0.11 for dry spells of at least 7 days.

The two datasets diverged over time. The ratio of weather-model to CHIRPS annual rainfall fell from
1.07 in the 1980s to 0.97, 0.91, 0.87 and 0.84 in the following decades. Weather-model annual
rainfall decreased by 48 mm per decade (*p* = 0.001) and seasonal rainy days by 8.4 days per
decade (*p* < 0.001), whereas CHIRPS showed +35 mm per decade (*p* = 0.010) and +0.5 days per
decade (*p* = 0.69).

The LOCI and quantile-mapping correction brought the number of rainy days and of heavy-rain days
close to CHIRPS in cross-validation, but not the drift: residual biases in annual rainfall were
−136 and +201 mm in the two test periods, with opposite signs depending on the calibration period
(Table S2). The weather-model rainfall was therefore not used further.

Weather-model ETo was lower than POWER ETo (4.78 against 5.19 mm day⁻¹, 1984–2024) and increased by
19.7 mm per decade (*p* < 0.001; POWER +1.4 mm, *p* = 0.92), but the two agreed within
0.3 mm day⁻¹ from September to November. Using it moved the regional end of season from 20 to
18 November (interannual *r* = 0.90) without changing its trend (Figure S1).

### 4.2 Seasonal climatology

Table 3 gives the regional climatology of the thirteen parameters from CHIRPS and TAMSAT. In
CHIRPS, the median onset over the 25 points was 1 May and the median end 20 November, for a season
of 203 days that concentrated 91 % of annual rainfall. At individual points, onset was the most
variable date: its interquartile range was 27 days (median over points; 18–38 days), against
11 days for the end (10–16 days). False starts were rare, 0.16 per year on average.

Most parameters varied with latitude (Fig. 4); false starts and dry spells of at least 15 days
showed weak gradients (|*r*| ≤ 0.42). Mean onset ranged from 12 April at the southernmost point (P30, 8.9° N) to 23 May at the
northernmost (P8, 10.8° N); it was correlated with latitude (*r* = 0.95) and was delayed by
22 days per degree northward. Mean end ranged from 13 November (P9) to 28 November (P37)
(*r* = −0.89 with latitude), season length from 175 to 230 days (*r* = −0.97) and annual rainfall
from 1,089 to 1,509 mm (−169 mm per degree, *r* = −0.72). Dry spells of at least 7 days ranged
from 1.0 per season in the north to 3.0 at P30 (*r* = −0.87).

**Table 3.** Regional climatology, 1983–2024 (mean of the 25 points), with CHIRPS and TAMSAT, and
classification of the climatological value (Section 3.6.5: agreement within 7 days or 10 %).

| Parameter | CHIRPS | TAMSAT | Difference | Interannual *r* | Class |
|---|---|---|---|---|---|
| Onset | 2 May | 2 May | −0.3 d | 0.36 | Robust |
| End | 20 Nov | 21 Nov | +1.2 d | 0.94 | Robust |
| Length (d) | 202 | 203 | +1.5 d | 0.58 | Robust |
| False starts (yr⁻¹) | 0.16 | 0.15 | −7 % | 0.56 | Robust |
| Seasonal rainfall (mm) | 1,144 | 1,083 | −5 % | 0.64 | Robust |
| Annual rainfall (mm) | 1,250 | 1,205 | −4 % | 0.69 | Robust |
| Contribution (%) | 91.3 | 89.7 | −2 % | 0.40 | Robust |
| Rainy days in season | 87 | 112 | +30 % | 0.68 | Dataset-dependent |
| Dry spells ≥ 7 d (per season) | 1.73 | 0.92 | −47 % | 0.40 | Dataset-dependent |
| Longest dry spell (d) | 10.5 | 8.5 | −19 % | 0.45 | Dataset-dependent |
| Intensity (mm per rainy day) | 13.3 | 9.7 | −27 % | 0.45 | Dataset-dependent |

*Dates of the regional mean series; the medians over points quoted in the text differ by one day.*

### 4.3 Dependence on the dataset and on the definitions

**Second satellite dataset.** TAMSAT had more light-rain days than CHIRPS (135 against 109 days
of at least 1 mm per year) and fewer heavy-rain days (9.7 against 15.8 days of at least 20 mm),
with a stable ratio of annual totals (0.94–0.98 by decade; trend of the ratio *p* = 1.0) (Fig. 5).
Mean dates and rainfall totals agreed within the thresholds of Section 3.6.5; dry spells, rainy
days and intensity did not (Table 3). Point means were strongly correlated between datasets for all five
parameters shown in Fig. 5 (*r* = 0.89–0.99), including those with an offset: TAMSAT gave 26 more rainy days and 0.8 fewer dry spells of at least 7 days per season on
average. The year-to-year sequence of the end of season was the same
in both datasets (*r* = 0.94), whereas that of onset was not (*r* = 0.36).

**Definition variants.** Among the fifteen variants (Fig. 6), the onset threshold had the largest
effect: raising it from 15 to 30 mm in 3 days moved mean onset from 17 April to 3 June and
shortened the season from 217 to 170 days. Halving or increasing the AWC by half moved the end of
season from 3 November to 4 December and the number of dry spells of at least 7 days from 1.1 to
2.2. A ±10 % change in ETo moved the end by about ±5 days. Bilinear extraction of CHIRPS increased
rainy days from 86 to 110 and reduced dry spells of at least 7 days from 1.7 to 1.0. Other variants
had smaller effects.

The sign of the trend in seasonal rainfall (+15 to +40 mm per decade), end of season (+1.2 to
+2.5 days per decade) and dry spells of at least 7 days (−0.07 to −0.18 per decade) was the same in
all fifteen variants. The sign of the onset trend changed with the onset threshold (−2.1 days per
decade at 15 mm, +4.7 days per decade at 30 mm). The trends in season length and in rainy days
changed sign in seven and three variants respectively.

### 4.4 Trends and their robustness

**Regional series.** In CHIRPS, the regional series of annual rainfall increased by 35 mm per
decade (*p* = 0.010) and seasonal rainfall by 31 mm per decade (*p* = 0.054); in TAMSAT, by 26 mm
(*p* = 0.003) and 28 mm (*p* = 0.008) per decade (Fig. 7). No other regional trend was significant
at 5 % in CHIRPS. In TAMSAT, seasonal rainy days increased (+2.7 days per decade, *p* = 0.041)
and dry spells of at least 7 days decreased (−0.13 per decade, *p* = 0.025). The Pettitt test detected no change point at the 5 % level in the CHIRPS regional series.

**Strict tests.** At point level (Table 4; Fig. S2), the false discovery rate correction kept or slightly increased the
number of significant points for annual rainfall (CHIRPS: 13 points with the modified test, 16
after FDR; TAMSAT: 22 and 23) and for seasonal rainfall in TAMSAT (12 and 13), and reduced it for
the other parameters. The seven points with a significant later end of season in CHIRPS (modified
test) did not survive the FDR correction, nor did the six points with a significant increase in
CHIRPS seasonal rainfall. Field significance was reached by annual rainfall in both datasets (CHIRPS
*p* = 0.019, TAMSAT *p* = 0.005), by seasonal rainfall in TAMSAT only (*p* = 0.019; CHIRPS
*p* = 0.056) and by the end of season in neither (CHIRPS *p* = 0.053, TAMSAT *p* = 1.0). With
permutation by 5-year blocks, field significance of annual rainfall was kept in TAMSAT
(*p* = 0.017) but not in CHIRPS (*p* = 0.103). Among the other parameters, field significance was reached for
false starts (*p* = 0.033) and intensity (*p* = 0.047) in CHIRPS only, and for seasonal rainy days
(*p* = 0.027) and dry spells of at least 15 days (*p* = 0.040) in TAMSAT only (Table S1).

**Gauge-only dataset.** The number of gauges in the GPCC box fell from about 91 per month on
average in 1983–2000 to about 4 in 2001–2020; the GPCC cells of the 25 points contained 12 to 22
gauges per month until 2000 and 0 to 1 afterwards (Fig. 8). Over 1983–2000, annual rainfall increased significantly in all three datasets (GPCC +124,
CHIRPS +137, TAMSAT +75 mm per decade, *p* ≤ 0.023); GPCC was correlated with CHIRPS at 0.86
and with TAMSAT at 0.50. Over 2001–2020, no trend was significant (*p* ≥ 0.074). The ratio of CHIRPS to GPCC annual rainfall showed no trend over 1983–2020
(*p* = 0.98).

**Start year.** Decadal mean annual rainfall in CHIRPS was 1,150 mm in the 1980s and 1,240–1,302 mm
in each following decade (TAMSAT: 1,127 mm, then 1,197–1,245 mm). The Sen slopes of annual and
seasonal rainfall remained positive for every start year from 1983 to 2005 in both datasets, but
were significant at 5 % only for series starting in 1983 (annual rainfall in both datasets,
seasonal rainfall in TAMSAT) or 1986 (annual rainfall in TAMSAT); the end-of-season slope was not
significant for any start year (Table S3).

**Table 4.** Strict trend tests, 1983–2024: Sen slope of the regional series (per decade),
modified Mann–Kendall p-value (Hamed–Rao), points with *p* < 0.05 before and after FDR correction,
field-significance p-value (simple / 5-year block permutation), and robustness class.

| Parameter | Dataset | Sen | *p* (HR) | Points *p* < 0.05 | After FDR | Field *p* | Class |
|---|---|---|---|---|---|---|---|
| Annual rainfall | CHIRPS | +35 mm | 0.010 | 13 | 16 | 0.019 / 0.103 | **Robust** |
| | TAMSAT | +26 mm | 0.003 | 22 | 23 | 0.005 / 0.017 | |
| Seasonal rainfall | CHIRPS | +31 mm | 0.054 | 6 | 0 | 0.056 / 0.229 | Indicative |
| | TAMSAT | +28 mm | 0.008 | 12 | 13 | 0.019 / 0.026 | |
| End of season | CHIRPS | +1.4 d | 0.13 | 7 | 0 | 0.053 / 0.158 | Indicative |
| | TAMSAT | +0.7 d | 0.54 | 0 | 0 | 1.0 / 1.0 | |
| Dry spells ≥ 7 d | CHIRPS | −0.11 | 0.19 | 2 | 0 | 0.28 / 0.32 | Indicative (decrease) |
| | TAMSAT | −0.13 | 0.025 | 1 | 0 | 0.61 / 0.77 | |
| Onset | CHIRPS | +0.6 d | 0.67 | 3 | 0 | 0.17 / 0.34 | Unreliable |
| | TAMSAT | −1.5 d | 0.27 | 2 | 2 | 0.31 / 0.24 | |
| Season length | CHIRPS | +0.9 d | 0.60 | 2 | 0 | 0.27 / 0.49 | Unreliable |
| | TAMSAT | +2.1 d | 0.22 | 2 | 0 | 0.30 / 0.21 | |
| Rainy days in season | CHIRPS | +0.5 d | 0.69 | 0 | 0 | 1.0 / 1.0 | Unreliable |
| | TAMSAT | +2.7 d | 0.041 | 8 | 4 | 0.027 / 0.032 | |

*Classes follow Section 3.6.5. Annual rainfall is not affected by the definition variants except
grid extraction; its class rests on the two datasets and on field significance with simple
permutation. Contribution, longest dry spell and intensity were not run through the definition
variants and are reported in Table S1.*

### 4.5 Sowing windows

For the regional mean and the standard onset threshold (20 mm in 3 days), the CHIRPS sowing
window ran from 24 May to 31 July for maize, 24 May to 18 July for upland rice and 24 May to
6 June for cotton, with maximum success probabilities of 93 %, 94 % and 88 % (Fig. 9; Table 5).
The window opened later with more cautious onset thresholds (2 May at 15 mm, 5 June at 25 mm,
24 June at 30 mm) and its end did not change, because the end is set by the success probability.
For cotton, the 80 % criterion was met on two days only at 25 mm and on no day at 30 mm.

With TAMSAT, regional windows started up to 10 days later or 4 days earlier and ended 4 to 8 days
later, and success probabilities were 5.8 to 8.3 percentage points higher on average.

At point level (CHIRPS, standard threshold), all 25 points had a maize window (median 25 May to
31 July), although at P30 the criterion was met on a single day; rice and cotton had a window at
24 points (medians 27 May to 18 July and 18 May to 7 June). With the 25 mm threshold, cotton had a window at
12 of 25 points with CHIRPS and 15 with TAMSAT.

Between datasets, the median shift of the point windows was small (start −6 to +10 days, end +3 to
+12 days, depending on crop and threshold) but reached 50 to 110 days at some points. A window was
flagged as uncertain (Section 3.7) at 7 points for maize, 8 for rice and 9 for cotton with the
standard threshold (5–11 points with the other thresholds, except 3–4 at 30 mm for maize and
cotton), and at no point for the regional mean. For maize, these were P1, P3, P25, P26, P30, P34
and P36: the minimum June success probability was 51–75 % with CHIRPS and 86–96 % with TAMSAT.
For cotton, success was below 70 % in June at all flagged points with both datasets. Merging periods separated by short dips (Section 3.7) changed the
window at 5 points for maize and at none for cotton; it reduced the number of maize points where
the two datasets differed by more than 15 days from 11 to 7.

**Table 5.** Regional sowing windows (mean of the 25 points) by crop, onset threshold and dataset.
Dates are the first and last days of the recommended window; values in brackets are the maximum
success probability. *LR*: no day meets the 80 % criteria; least risky period shown.

| Crop | Threshold | CHIRPS | TAMSAT |
|---|---|---|---|
| Maize (100 d) | 15 mm | 2 May – 31 Jul (93 %) | 3 May – 4 Aug (99 %) |
| | 20 mm | 24 May – 31 Jul | 20 May – 4 Aug |
| | 25 mm | 5 Jun – 31 Jul | 15 Jun – 4 Aug |
| | 30 mm | 24 Jun – 31 Jul | 1 Jul – 4 Aug |
| Upland rice (110 d) | 15 mm | 2 May – 18 Jul (94 %) | 3 May – 24 Jul (99 %) |
| | 20 mm | 24 May – 18 Jul | 20 May – 24 Jul |
| | 25 mm | 5 Jun – 18 Jul | 15 Jun – 24 Jul |
| | 30 mm | 24 Jun – 18 Jul | 1 Jul – 24 Jul |
| Cotton (150 d) | 15 mm | 2 May – 6 Jun (93 %) | 3 May – 14 Jun (99 %) |
| | 20 mm | 24 May – 6 Jun (88 %) | 20 May – 14 Jun (99 %) |
| | 25 mm | 5 Jun – 6 Jun (81 %) | *LR* 28 May – 8 Jun (98 %) |
| | 30 mm | *LR* 2 Jun – 8 Jun (83 %) | *LR* 19 Jun – 20 Jun (68 %) |

*(≈ 1,950 words excluding tables; Tables 3–5 in the text, Tables S1–S3 in the supplement.)*

---

**Figures referred to in this section**: files in `article/figures/` (English, black and grey),
captions in `article/figure_captions.md`. Fig. 3 weather model; Fig. 4 climatology maps; Fig. 5
CHIRPS–TAMSAT agreement; Fig. 6 sensitivity; Fig. 7 regional series and trends; Fig. 8 GPCC;
Fig. 9 sowing windows; Fig. S1 ETo; Fig. S2 point trends; Fig. S3 monthly regime; Tables S1–S3 in
`supplementary_tables.md` (Table S1 in `tableS1_strict_tests.md`).
