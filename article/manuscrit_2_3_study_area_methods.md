# Draft — Sections 2 (Study area) and 3 (Data and methods)

*Working draft for author review, 8 December 2026. Author–date citations; every DOI is in
`phase2_revue_litterature.md`. All values come from the project outputs (`VALIDATION.md`,
`analyse_saison/`); nothing is estimated for the text.*

*The weather-model dataset is named meteoblue (author's decision, 9 December 2026).*

---

## 2. Study area

The study covers the Sudanian savanna of northwestern Côte d'Ivoire, between 8.9° and 10.8° N
and 7.75° and 6.25° W (Fig. 1). The 25 analysis points lie in the Bagoué (8 points), Kabadougou
(7), Folon (6), Poro (1) and Worodougou (1) regions, and two lie just across the
border with Mali. The points are those of the daily weather-model series available for the
region (meteoblue), spaced 0.25° to 0.5° apart; they were kept for all datasets so that
every product is compared at the same locations.

The region is a gently undulating plateau at 350–450 m above sea level. Soils at the points are
sandy clay loams (SoilGrids, 0–100 cm: 34–46 % sand, 28–39 % clay, 1.1–1.6 % organic matter),
with an estimated available water capacity of 118–131 mm (Section 3.3). This narrow range means
that differences in the end of the season between points are driven by rainfall and evaporative
demand rather than by soils.

The rainfall regime is unimodal, controlled by the seasonal migration of the West African
monsoon (Liebmann et al., 2012). In CHIRPS, mean annual rainfall over 1983–2024 is 1,250 mm,
from 1,089 mm at the northernmost point (Mali border) to 1,509 mm in the south of the area.
Monthly rainfall rises from April, peaks in August (312 mm; Fig. S3) and falls sharply after October;
November to March receive about 5 % of the annual total. The rainy season, as defined in
Section 3.4, starts around early May, ends around 20 November and concentrates 91 % of the annual
rainfall. Rainfed maize, upland rice and cotton dominate the cropping systems; the region belongs to the national cotton belt.

Two features make the region representative of a wider class of environments. First, it sits on
the steep south–north rainfall gradient of the Sudanian zone, which it shares with southern Mali,
western Burkina Faso, northern Ghana and northern Guinea: mean onset dates differ by six weeks
over about 210 km. Second, its in-situ rainfall record is interrupted. The rain-gauge network that
fed the Global Precipitation Climatology Centre (GPCC) analyses used about 90 gauges per month on
average in a 5.5° × 5.5° box around the area until 2000 and only 2 to 7 from 2001 to 2020, when the north of
the country was largely unobserved during and after the 2002–2011 political crisis (Section 3.2).
Any trend analysis for the past two decades therefore rests on satellite estimates that are no
longer anchored by local gauges — a situation shared by many conflict-affected or
under-resourced agricultural regions (Washington et al., 2006; Dinku, 2019).

*(≈ 430 words.)*

---

## 3. Data and methods

### 3.1 Overview

The workflow (Fig. 2) computes thirteen seasonal rainfall parameters at 25 points for each year
from 1983 to 2024, then subjects each parameter, and each of its trends, to four independent
checks: (i) change of rainfall dataset, (ii) change of definition and parameter values, (iii)
strict trend testing that accounts for autocorrelation, multiplicity and spatial dependence, and
(iv) change of the start year of the series. Each result is then classified as robust,
indicative or unreliable (Section 3.6.5). Crop sowing windows are then derived (Section 3.7) and recomputed with the second satellite
dataset. All processing used open Python
code (Data availability).

### 3.2 Rainfall datasets

**CHIRPS v2.0** (Funk et al., 2015) blends thermal-infrared cold-cloud duration, a
high-resolution climatology and station observations. We used the daily series regridded to
0.25° by the TAMSAT group, 1983–2024, and took the value of the grid cell containing each point
(bilinear interpolation was tested as a variant, Section 3.6.2). Six days (26–31 December) are
missing in 2020 and 2022–2024; they fall in the dry season and were set to zero. CHIRPS is the
reference dataset of the analysis because it performs best at monthly and seasonal scales in
West African evaluations (Satgé et al., 2020; Garba et al., 2023; Kouakou et al., 2023).

**TAMSAT v3.1** (Maidment et al., 2017) estimates daily rainfall from Meteosat thermal-infrared
imagery with a calibration against historical gauge climatology that is fixed in time, which
makes it insensitive to changes in the number of gauges reporting each year. It has been
recommended for long-term variability studies in West Africa (Houngnibo et al., 2023). We used
the daily 0.25° version on the same grid as CHIRPS, 1983–2024, with the same grid-cell rule.

**GPCC Full Data Monthly v2022** (Becker et al., 2013; Schneider et al., 2014) interpolates
quality-controlled gauge observations only, without satellite input, at 0.5°, and reports for each
cell and month the number of gauges used. It ends in 2020. We extracted monthly rainfall at the
cell of each point (15 distinct cells for the 25 points) and the number of gauges in those cells
and in a 7–12.5° N, 10–4.5° W box. GPCC was used only for annual and May–October totals, since
it has no daily resolution.

**Weather-model dataset (meteoblue).** Daily rainfall and reference evapotranspiration (ETo) at
the 25 points, 1940–2024, from the historical archive of meteoblue AG (Basel, Switzerland), a
commercial numerical-weather-model provider. This dataset is typical of the model-based series increasingly
offered to agricultural users in data-scarce regions. It was evaluated, not used (Section 4.1).

### 3.3 Reference evapotranspiration and soil water capacity

Daily ETo was computed with the FAO-56 Penman–Monteith equation (Allen et al., 1998) from NASA
POWER daily meteorology (Agroclimatology community; https://power.larc.nasa.gov): maximum, minimum and mean air
temperature at 2 m, dew-point temperature, wind speed at 2 m, all-sky surface shortwave radiation
and surface pressure, with the elevation of the POWER grid cell. POWER provides daily radiation
from 1984 only; for 1983, ETo was set to the 1984–2024 mean of the same calendar day at each point.
ETo from the weather-model dataset was compared with POWER ETo over 1984–2024 (means, annual
cycle, interannual correlation, trends) and both were used to compute the end of the season, to
measure the effect of the ETo source.

Available water capacity (AWC) of each point was estimated from SoilGrids 2.0 (Poggio et al.,
2021) sand, clay and organic-carbon contents for the six standard depths down to 100 cm, using the
pedotransfer functions of Saxton and Rawls (2006): AWC = Σ (θ₋₃₃ kPa − θ₋₁₅₀₀ kPa) × layer
thickness. AWC ranged from 118 to 131 mm (mean 124 mm).

### 3.4 Seasonal rainfall parameters

For each point and year, the thirteen parameters of Table 1 were computed from daily rainfall
*P*, daily ETo and the point's AWC. A rainy day is a day with *P* ≥ 1 mm and a dry spell is a run
of consecutive days with *P* < 1 mm.

**Onset** follows the agronomic definition of Sivakumar (1988): the first day from 1 March on
which the 3-day rainfall total reaches 20 mm, provided that no dry spell longer than 7 days occurs
in the following 30 days. Each 3-day accumulation of 20 mm that fails this condition is counted
as a **false start**, and the search resumes after the failing dry spell; the search stops on
31 August.

**End of season** is derived from a daily single-bucket water balance,
S*ₜ* = min[AWC, max(0, S*ₜ₋₁* + P*ₜ* − ETo*ₜ*)], started empty on 1 January: the end is the
first day from 1 September on which the store S is empty. The balance is continued 60 days into
the following year so that late seasons are not truncated.

**Within-season parameters** are computed between onset and end: number of rainy days, seasonal
rainfall, mean intensity (seasonal rainfall per rainy day), number of dry spells of at least 7,
10 and 15 days and the longest dry spell. The final drying run that ends the season is excluded
from the dry-spell counts. **Seasonal contribution** is the ratio of seasonal to annual
(1 January–31 December) rainfall.

**Table 1.** Seasonal rainfall parameters.

| Parameter | Definition | Unit |
|---|---|---|
| Onset | First day ≥ 1 Mar with ≥ 20 mm in 3 days and no dry spell > 7 days in the next 30 days | day of year |
| End | First day ≥ 1 Sep with an empty soil-water store (AWC of the point) | day of year |
| Length | End − onset | days |
| False starts | 3-day totals ≥ 20 mm before onset followed by a dry spell > 7 days | number yr⁻¹ |
| Rainy days | Days ≥ 1 mm between onset and end | days |
| Seasonal rainfall | Rainfall between onset and end | mm |
| Annual rainfall | Rainfall, 1 Jan–31 Dec | mm |
| Contribution | Seasonal / annual rainfall | % |
| Dry spells ≥ 7, ≥ 10, ≥ 15 days | Runs of days < 1 mm within the season, final drying excluded | number |
| Longest dry spell | Longest run of days < 1 mm within the season | days |
| Intensity | Seasonal rainfall / rainy days | mm day⁻¹ |

Point statistics (mean, median, quartiles, coefficient of variation) and regional series (mean of
the 25 points for each year) were computed for 1983–2024.

### 3.5 Trend statistics

Monotonic trends were tested with the Mann–Kendall test (Mann, 1945) with tie correction and
quantified with the Sen (1968) slope, expressed per decade. Abrupt changes were located with the
Pettitt (1979) test. Section 3.6.3 describes the stricter tests applied to them.

### 3.6 Robustness framework

#### 3.6.1 Dataset dependence

*Weather-model rainfall.* Rainfall frequency and amount distributions, the interannual
correlation of annual totals and the ratio of weather-model to CHIRPS rainfall by decade were
compared over 1983–2024, and all thirteen parameters were computed from both datasets. We also
tested whether a stationary statistical correction could make the weather-model series usable:
local intensity scaling of wet-day frequency (LOCI; Schmidli et al., 2006) followed by empirical
quantile mapping of intensities (Gudmundsson et al., 2012), fitted per point and calendar month
(3-month moving window). The correction was evaluated by split-sample cross-validation (fit on
1983–2003, test on 2004–2024, and the reverse) on the parameters used in this study.

*Independent satellite dataset.* All parameters were recomputed with TAMSAT v3.1 and compared with
CHIRPS: means, interannual correlation of the regional series, Sen slopes and the number of
points with the same trend sign.

*Gauge-only dataset.* Annual and May–October totals from CHIRPS, TAMSAT and GPCC were compared over
1983–2020 as a whole and separately for 1983–2000, when GPCC cells contained gauges, and
2001–2020, when they did not. Agreement during the gauged period is the only test of the satellite
trends against observations available in this region.

*ETo source.* End of season, length and dry spells were recomputed with weather-model ETo instead of
POWER ETo (Section 3.3).

#### 3.6.2 Definition sensitivity

Fifteen one-at-a-time variants were run around the reference configuration (Table 2). Each
variant changes one choice that the literature leaves open: the onset threshold (Ati et al.,
2002; Fitzpatrick et al., 2015; Kouadio et al., 2026), the tolerated dry spell, the start of the
onset search, the AWC, the rainy-day threshold, the ETo level and the extraction method of the
gridded data. For each variant, regional means and Sen slopes of the main parameters were
recorded.

**Table 2.** Definition variants (one change at a time from the reference).

| Factor | Reference | Variants |
|---|---|---|
| Onset rainfall threshold (3 days) | 20 mm | 15, 25, 30 mm |
| Longest dry spell tolerated after onset | 7 days | 10, 14 days |
| Start of onset search | 1 March | 1 April, 15 April |
| Available water capacity | SoilGrids, per point | 100 mm everywhere; SoilGrids × 0.5; × 1.5 |
| Rainy-day threshold | 1 mm | 0.5, 2.5 mm |
| ETo | POWER | × 0.9, × 1.1 |
| Grid extraction | Cell of the point | Bilinear interpolation |

#### 3.6.3 Strict trend testing

Three corrections were applied to the trends of Section 3.5.

*Serial correlation.* The modified Mann–Kendall test of Hamed and Rao (1998) inflates the variance
of the test statistic according to the significant lag autocorrelations (|*r*ₖ| > 1.96/√*n*) of
the ranks of the detrended series (Sen slope removed). The correction factor was bounded below by
1, so that negative autocorrelation cannot make the test more permissive than the original one.

*Multiplicity.* With 25 points per parameter, about one point is expected to be significant at
5 % by chance alone. Point p-values were adjusted with the false discovery rate procedure of
Benjamini and Hochberg (1995) at *q* = 0.10, the level recommended by Wilks (2016) for spatially
correlated fields to control the global error rate near 0.05.

*Field significance.* The number of points with |*z*| > 1.96 was compared with its distribution
under the null hypothesis of no trend, obtained from 2,000 permutations of the years applied
simultaneously to all points (Livezey and Chen, 1983), which preserves the spatial correlation
between points. Because simple permutation destroys any autocorrelation between successive years,
the test was repeated by permuting blocks of five consecutive years, a more conservative version.

These tests were applied to the CHIRPS and TAMSAT parameter series. The regional mean series was
tested with both the original and modified Mann–Kendall tests.

#### 3.6.4 Start-year sensitivity

Because 1983–1984 were among the driest years of the record, Sen slopes and Mann–Kendall p-values
of annual rainfall, seasonal rainfall and end of season were recomputed for series starting in
1983, 1986, 1990, 1995, 2000 and 2005 (all ending in 2024), for CHIRPS and TAMSAT.

#### 3.6.5 Classification

Each climatological value and each trend was assigned to one of three classes using explicit
criteria, fixed before the results were summarised:

- **Climatological values** are *robust* when CHIRPS and TAMSAT agree within 7 days (dates) or 10 %
  (amounts and counts) and the value stays within the same limits in the definition variants that
  do not change its definition; otherwise they are *dataset-dependent*.
- **Trends** are *robust* when the Sen slope has the same sign in all definition variants and in
  both satellite datasets, and the regional trend is field-significant (simple permutation test,
  *p* < 0.05) in both datasets; the block-permutation result is reported alongside; *indicative* when the sign is consistent but field significance is
  not reached in both datasets; and *unreliable* when the sign changes with the definition or the
  dataset.

### 3.7 Sowing windows

Sowing success was evaluated for every calendar day from 1 April to 31 August of each year at
each point, for three crops: maize (100-day cycle, flowering 55 days after sowing), upland rice
(110 days, flowering at day 75) and cotton (150 days, flowering at day 70). A sowing on day *d*
succeeds when three conditions hold: (i) no dry spell longer than 7 days in the 30 days after
sowing (emergence and establishment); (ii) no dry spell longer than 7 days from 14 days before to
7 days after flowering, the stage most sensitive to water stress; and (iii) the crop reaches
maturity (*d* + cycle length) before the end of the season of that year. The probability of
success for each day is the fraction of the 42 years satisfying the three conditions, smoothed by
a centred 15-day moving average.

The probability that the season has already started by day *d* was computed for four onset
thresholds (15, 20, 25 and 30 mm in 3 days), which correspond to increasingly cautious farmer
attitudes. Days on which success is at least 80 % and the season has started in at least 80 % of
years were grouped into periods; two periods separated by a dip of at most 15 days (the width of
the smoothing window) during which success stays at or above 75 % were merged, so that a short
dip does not split a window. The recommended sowing window is the longest resulting period;
other periods meeting the criteria are reported. Where no day meets both
conditions, the least risky period is reported instead: days with success within 5 percentage
points of the maximum and a season started in at least 50 % of years. Crop parameters were taken
from the literature and were not calibrated in the field; the windows are therefore
climatological guidance, not yield predictions. Because the success criteria depend on dry spells,
whose frequency differs between datasets, success probabilities and windows were recomputed with
TAMSAT v3.1 with the same rules and compared with CHIRPS, for the regional mean and for each
point (start and end of the window, maximum success, and mean difference in success probability).
A point-level window was flagged as uncertain when its start or end differed by more than 15 days
between the two datasets, or when only one dataset reached the 80 % criterion.

### 3.8 Web application

Results are delivered through a static web page (Data availability) that displays, for any point
or the regional mean, crop and onset threshold: the sowing window, success and onset
probabilities by date, maps of the thirteen parameters and their trends, the monthly regime,
annual series with Sen slopes, and a statement of the limits and of the robustness class of each
trend. The page needs no server and no account, so that it can be used by extension services
with limited connectivity.

---

**Figures referred to in this section (to be finalised):**
- Fig. 1 — Location map (`figures/fig1_location.png`).
- Fig. 2 — Workflow diagram: data → parameters → four robustness checks → classification →
  sowing windows and web application (`figures/fig2_workflow.png`).
