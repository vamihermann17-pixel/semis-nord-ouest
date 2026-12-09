# Which rainy-season parameters and trends can be trusted where rain gauges have disappeared? A multi-source robustness framework applied to sowing windows in the Sudanian savanna of Côte d'Ivoire

**Running title:** Robust rainy-season indicators where gauges are scarce

Bi Vami Hermann N'Guessan¹ ∗, Kouadio Justin Konan¹, Djaha Levix Nadir Koffi¹, Mahaman Bachir Saley¹

¹ Centre Universitaire de Recherche et d'Application en Télédétection (CURAT), Université Félix
Houphouët-Boigny, Abidjan, Côte d'Ivoire

**Corresponding author (∗):** Bi Vami Hermann N'Guessan, CURAT, Université Félix Houphouët-Boigny,
Abidjan, Côte d'Ivoire. E-mail: vami.nguessan@ufhb.edu.ci. ORCID: 0009-0002-5388-2353



## Abstract

Agro-climatic studies in West Africa derive rainy-season parameters and their trends from
a single rainfall dataset and a single definition, although gauge networks have declined and
gridded products differ. We propose a framework that classifies each seasonal parameter and trend
as robust, indicative or unreliable, and apply it to 25 points in northwestern Côte d'Ivoire over
1983–2024. The framework confronts two satellite products (CHIRPS and TAMSAT), a gauge-only
product, a commercial weather-model dataset, two evapotranspiration sources, fifteen definition
variants, several start years, multiple-testing correction and field-significance tests. The
weather-model dataset produced about 45 % more rainy days than CHIRPS and diverged from it over
time, and correction did not remove this drift. Mean onset (2 May), end (20 November),
season length and rainfall totals were robust, whereas rainy days, dry spells and intensity
depended on the satellite product; dry spells of at least 7 days differed by 47 %. Only the
increase in annual rainfall (+26 to +35 mm per decade) was a robust trend; it was concentrated
before 2000 and lost significance when series started after 1986. The later end of season and
fewer dry spells were indicative; the onset trend changed sign with the onset threshold. Sowing
windows derived from robust parameters ran from late May to the end of July for maize, to
mid-July for upland rice and to early June for cotton, but were uncertain at 7 to 9 of the 25
points. Where gauges are scarce, the dataset dependence of each result should be reported.

**Keywords:** rainy season; dry spells; sowing window; rain gauges; Côte d'Ivoire; CHIRPS; TAMSAT; field significance


## 1. Introduction

Rain-fed farming in the Sudanian savanna of West Africa depends on one decision taken each year
without knowing how the season will unfold: when to sow. Sowing too early exposes seedlings to the
dry spells that often follow the first rains; sowing too late shortens the growing period before
the soil dries out at the end of the season (Sivakumar, 1988; Marteau et al., 2011). Agro-climatic
studies therefore describe the rainy season through a set of parameters — onset, end, length,
false starts, dry spells, seasonal rainfall — and test whether these parameters change over time,
because a trend in onset or in dry spells would call for a change in sowing advice (Stern et al.,
1981; Amekudzi et al., 2015; Mendes et al., 2025). The results feed climate services for farmers,
which are expected to rest on sound and locally relevant information (Hansen et al., 2019).

These studies usually rest on three assumptions that are rarely tested together. The first is that
the rainfall dataset does not change the conclusion. In much of West Africa, daily rain-gauge
networks have declined since the 1980s and their data are often not shared (Washington et al.,
2006; Dinku, 2019), so studies rely on gridded products instead. Satellite products such as the
Climate Hazards group Infrared Precipitation with Stations (CHIRPS; Funk et al., 2015) and the
Tropical Applications of Meteorology using SATellite data (TAMSAT; Maidment et al., 2017) differ in
how they estimate rainfall, and their relative skill depends on the time step, the region and the
variable considered (Dinku et al., 2018; Satgé et al., 2020; Macharia et al., 2022; Bagiliko et
al., 2025). Daily rainfall from weather models and reanalyses, now widely distributed through
commercial weather services, tends to rain too often and too lightly (Dai, 2006; Stephens et al.,
2010), which directly affects dry spells and false starts. Over Africa, some datasets show spurious
rainfall variability, linked in part to the decline in gauge density, which distorts the trends
computed from them (Maidment et al., 2015). Yet onset and dry-spell trends are often
reported from a single product.

The second assumption is that the parameters are well defined. Onset can be defined by agronomic
rules, by rainfall accumulation thresholds or by objective methods based on the annual cycle, and
these definitions give different dates for the same series (Ati et al., 2002; Fitzpatrick et al.,
2015; Dunning et al., 2016). At Lamto, in central Côte d'Ivoire, four definitions gave mean onset
dates up to 32 days apart (Kouadio et al., 2026). A trend detected with one rainfall threshold may
therefore not hold with another.

The third assumption is that a trend significant at a given point is a result. With many
neighbouring grid points and many parameters, some tests will be significant by chance; points
taken from the same grid are not independent, and annual series can be autocorrelated (Hamed and
Rao, 1998; Wilks, 2016). Field significance (Livezey and Chen, 1983) and control of the false
discovery rate (Benjamini and Hochberg, 1995; Wilks, 2016) address these issues but remain rare
in agro-climatic studies. Trend estimates also depend on the start year: in West Africa, series
that begin in the dry 1980s include the partial recovery of rainfall that followed (Nicholson,
2005; Lebel and Ali, 2009), and the recovery remains incomplete in the west of the region
(Nicholson et al., 2018).

Northern Côte d'Ivoire illustrates these difficulties. Station studies report a decline in
rainfall and a shorter season up to 2000 at Boundiali and Korhogo (Dekoula et al., 2019) and a
shift to drier conditions around 1982 in the north of the country (Konaté et al., 2023), whereas a
study of the Sudanian zone combining stations and farmer surveys reports a return to wetter
conditions since 2008 (Timité et al., 2022). These results cover different periods and stations,
and the stations are few. No study of the region has tested which seasonal parameters and which
trends hold across datasets, definitions, periods and multiple-testing corrections, nor used
such a screening to build sowing advice.

This study addresses that gap for northwestern Côte d'Ivoire, a unimodal Sudanian savanna, over
1983–2024. We propose a robustness framework that classifies each seasonal parameter and each
trend as robust, indicative or unreliable. The framework confronts two satellite products
(CHIRPS and TAMSAT), a gauge-only product (GPCC) for the period when gauges exist, a commercial
weather-model dataset (meteoblue), two sources of reference evapotranspiration, fifteen
variants of the parameter definitions, three start years and field-significance tests. We then
derive sowing windows for maize, upland rice and cotton from the robust parameters only, and
flag the points where the two satellite products disagree. Four questions structure the paper:
(1) Can the weather-model dataset be used for seasonal parameters? (2) What is the climatology of
the season, and which of its parameters depend on the rainfall dataset or on the definition?
(3) Which trends are robust? (4) Which sowing windows can be recommended, and where are they
uncertain? The procedure uses open data, apart from the weather-model counter-example, and applies wherever
gridded products have replaced gauge observations.

## 2. Study area

The study covers the Sudanian savanna of northwestern Côte d'Ivoire, between 8.9° and 10.8° N
and 7.75° and 6.25° W (Figure 1). The 25 analysis points lie in the Bagoué (8 points), Kabadougou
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
Monthly rainfall rises from April, peaks in August (312 mm; Figure S3) and falls sharply after October;
November to March receive about 5 % of the annual total. The rainy season, as defined in
Section 3.4, starts around early May, ends around 20 November and concentrates 91 % of the annual
rainfall. Rainfed maize, upland rice and cotton dominate the cropping systems; the region belongs to the national cotton belt.

Two features make the region representative of a wider class of environments. First, it sits on
the steep south–north rainfall gradient of the Sudanian zone, which it shares with southern Mali,
western Burkina Faso, northern Ghana and northern Guinea: mean onset dates differ by six weeks
over about 210 km. Second, its in-situ rainfall record is interrupted. The rain-gauge network that
fed the Global Precipitation Climatology Centre (GPCC) analyses used about 90 gauges per month on
average in a 5.5° × 5.5° box around the area until 2000 and only 2 to 7 from 2001 to 2020
(Section 3.2).
Any trend analysis for the past two decades therefore rests on satellite estimates that are no
longer anchored by local gauges — a situation shared by many conflict-affected or
under-resourced agricultural regions (Washington et al., 2006; Dinku, 2019).


---

## 3. Data and methods

### 3.1 Overview

The workflow (Figure 2) computes thirteen seasonal rainfall parameters at 25 points for each year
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

## 4. Results

### 4.1 Weather-model rainfall and ETo

The weather-model rainfall differed from CHIRPS in frequency, intensity and trend (Figure 3). Over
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

Most parameters varied with latitude (Figure 4); false starts and dry spells of at least 15 days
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
with a stable ratio of annual totals (0.94–0.98 by decade; trend of the ratio *p* = 1.0) (Figure 5).
Mean dates and rainfall totals agreed within the thresholds of Section 3.6.5; dry spells, rainy
days and intensity did not (Table 3). Point means were strongly correlated between datasets for all five
parameters shown in Figure 5 (*r* = 0.89–0.99), including those with an offset: TAMSAT gave 26 more rainy days and 0.8 fewer dry spells of at least 7 days per season on
average. The year-to-year sequence of the end of season was the same
in both datasets (*r* = 0.94), whereas that of onset was not (*r* = 0.36).

**Definition variants.** Among the fifteen variants (Figure 6), the onset threshold had the largest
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
(*p* = 0.003) and 28 mm (*p* = 0.008) per decade (Figure 7). No other regional trend was significant
at 5 % in CHIRPS. In TAMSAT, seasonal rainy days increased (+2.7 days per decade, *p* = 0.041)
and dry spells of at least 7 days decreased (−0.13 per decade, *p* = 0.025). The Pettitt test detected no change point at the 5 % level in the CHIRPS regional series.

**Strict tests.** At point level (Table 4; Figure S2), the false discovery rate correction kept or slightly increased the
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
gauges per month until 2000 and 0 to 1 afterwards (Figure 8). Over 1983–2000, annual rainfall increased significantly in all three datasets (GPCC +124,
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
6 June for cotton, with maximum success probabilities of 93 %, 94 % and 88 % (Figure 9; Table 5).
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

## 5. Discussion

### 5.1 A weather-model dataset is not a substitute for observed rainfall

The weather-model dataset (meteoblue) failed on two counts that statistical correction
could not fix. Its frequency bias — about 45 % more rainy days than CHIRPS and half as many heavy-rain
days — matches the tendency of weather and climate models to rain too often and too lightly (Dai,
2006; Stephens et al., 2010). For agro-climatic work, this bias is not a detail: it fills the dry
spells and false starts that sowing advice is meant to anticipate, and it gave 0.7 dry spells of at
least 7 days per season instead of 1.7. Frequency adjustment and quantile mapping removed most of
this bias in cross-validation. They did not remove the drift: the weather-model rainfall fell by
48 mm per decade while CHIRPS rose by 35 mm per decade, and the residual bias of the corrected
series changed sign with the calibration period (Table S2). A correction calibrated on one period
cannot correct a dataset whose error changes over time. Spurious variability of this kind has
already been found in gridded rainfall datasets over Africa, where it was linked in part to changes
in the underlying observations (Maidment et al., 2015); we cannot identify its cause in the
weather-model archive, which does not document its inputs over time.

Historical series from commercial weather services, often the most accessible daily data for a
given location, should therefore not be used for seasonal parameters or trends without an
independent check. The weather-model ETo, by contrast, agreed with POWER from September to
November, when ETo controls the end of season: a variable can be unusable for one purpose and
acceptable for another, which is why the framework tests each variable for the use made of it.

### 5.2 What the rainfall dataset changes, and what it does not

CHIRPS and TAMSAT agreed on mean dates and rainfall totals and disagreed on the parameters built
from rain-day counts: rainy days, dry spells, longest dry spell and intensity. This split follows
from how the products distribute rainfall in time. TAMSAT gave more light-rain days and fewer
heavy-rain days than CHIRPS for nearly the same total, which shortens dry spells and lowers
intensity. Evaluations against gauges show that each product has its strengths — TAMSAT detects
rainy days reliably and performs best at daily scale in Burkina Faso, whereas CHIRPS performs best
at dekadal and monthly scales (Maidment et al., 2017; Garba et al., 2023) — but none of these
evaluations covers northwestern Côte d'Ivoire, and we have no gauge data to decide which product is
closer to the truth there. The 47 % difference in dry spells of at least 7 days must therefore be
read as an uncertainty, not as an error of one product.

This matters because dry spells are the parameter on which sowing risk depends most. A study based
on CHIRPS alone would report nearly twice as many dry spells as one based on TAMSAT alone, and both
would appear consistent, because the two products ranked the points in the same order (*r* = 0.89
for point means). Agreement in the spatial pattern does not imply agreement in the values.

The two datasets also differed on the year-to-year sequence of onset (*r* = 0.36), not on its mean.
Local onset depends on whether one rainfall event crosses a threshold, so small differences in
daily amounts move it by weeks in a given year. Comparisons of onset definitions over West Africa
found the same contrast between consistent regional means and highly variable local onsets
(Fitzpatrick et al., 2015), and regional approaches were proposed precisely because local onset
dates are sensitive to the thresholds used (Boyard-Micheau et al., 2013). The end of season, set by
the soil water balance, integrates rainfall over several weeks and was far more consistent between
datasets (*r* = 0.94). For monitoring the onset of a given season, the choice of dataset therefore
matters more than for describing its climatology.

Among the definition choices, the onset threshold had the largest effect (47 days between 15 and
30 mm), consistent with the rainfall amount threshold being the most influential parameter of
onset definitions (Boyard-Micheau et al., 2013). The available water capacity had the largest
effect on the end of season and on dry spells, which makes soil data as important as rainfall
data for these two parameters.

### 5.3 Which trends can be reported

Of the thirteen parameters, only annual rainfall had a trend classed as robust: it increased in
both datasets and in all variants and was field-significant in both datasets with simple
permutation. Three qualifications limit this result. First, the increase is concentrated in the
first two decades. GPCC, which still had 12 to 22 gauges per month in the cells of the points
before 2000, confirms the rise over 1983–2000; after 2000, no dataset shows a significant trend.
Second, the trend depends on the start year: decadal means rose from the 1980s to the 1990s and then
remained at a similar level, and the trend lost significance when the series started after 1986.
The 1983–2024 trend therefore describes a recovery from the dry 1980s rather than a steady increase.
Third, with block permutation, which accounts for serial correlation, field significance was kept
in TAMSAT but not in CHIRPS.

This recovery agrees with station studies of the wider region. Rainfall has recovered across the
Sahel since the 1980s, with a later retreat of the rainy season and more rainy days (Sanogo et al.,
2015), although the recovery is not complete and has been weaker in the west than in the east
(Nicholson et al., 2018). In the Sudanian zone of Côte d'Ivoire, a return to wetter conditions has
been reported since 2008 from stations and farmer surveys (Timité et al., 2022). Studies that found
a decline in the north of the country covered earlier periods: Dekoula et al. (2019) found lower
seasonal rainfall, an earlier end and a shorter season at Boundiali and Korhogo over 1951–2000, and
Konaté et al. (2023) placed a shift from wet to dry conditions in the north around 1982. Our series
begins at the end of that dry period. The two sets of results are compatible: rainfall fell until
the early 1980s and partly recovered afterwards. For the north, Konaté et al. (2023) reported shorter dry spells in the dry period, and our two
datasets show no lengthening of dry spells since 1983.

The later end of season and the decrease in dry spells are indicative: their sign is stable across
datasets and definitions, but field significance was not reached in both datasets. Their sign
matches the later retreat found in the Sahel (+2 days per decade; Sanogo et al., 2015), but our
data do not allow them to be stated as established. The onset trend changed sign with the onset
threshold and is unreliable, in line with the scarcity of significant onset trends in West Africa
(Mendes et al., 2025) and at Lamto (Kouadio et al., 2026).

The point-level results show why these tests matter. Seven points had a significant later end of
season in CHIRPS; none survived the false discovery rate correction. Reported alone, they would
have suggested a local change that the data do not support, the overstatement described by Wilks
(2016). For annual rainfall, in contrast, the correction kept or increased the number of
significant points: it removes isolated results, not coherent ones.

### 5.4 Sowing windows

With the standard onset threshold, the regional sowing window opened on 24 May for all three crops,
about three weeks after the median onset. The difference is not a contradiction: onset marks the
first rains that meet a threshold, whereas the window requires, in addition, that sowing succeeds in
at least 80 % of years. Crop modelling across the Sudanian region of West Africa reached a similar
conclusion, finding that sowing just after the first rains carries a higher risk of water stress
and that delaying sowing to mid-June secures optimal maize yields in the savanna (Agoungbome et al.,
2023). The window closed at the end of July for maize and mid-July for rice, and lasted only two
weeks for cotton, whose 150-day cycle must fit before the end of the season.

The windows inherit the dataset dependence of dry spells. TAMSAT gave success probabilities 6 to
8 percentage points higher on average than CHIRPS, and at 7 to 9 of the 25 points the window differed by more
than 15 days between datasets or was found with only one of them. At the flagged maize points, the
difference came from June: CHIRPS gave a lower success probability in June (51–75 %) than TAMSAT
(86–96 %), which split or shortened the CHIRPS window. The regional windows were not flagged. We
therefore recommend the regional windows as the main advice and the point windows only where both
datasets agree; the web application shows this control for each point and crop. Where they
disagree, the CHIRPS window is the more cautious choice, but not necessarily the more accurate one.

### 5.5 Transferability

The framework requires no local data beyond what is openly available for any region: two satellite
rainfall products, a gauge-only product, a reanalysis or model-based ETo, and a soil database. It
can be applied wherever gauge observations have declined and gridded products have become the main
source of rainfall data, which includes much of the Sudanian and Sahelian belt and other regions
where observation networks have been disrupted. Three conditions limit its use.

First, agreement between CHIRPS and TAMSAT is not independent evidence. Both rely on Meteosat
thermal-infrared data, so they can share errors, especially where neither is calibrated with recent
gauges. In our region, this applies after 2000, when the GPCC cells of the points held no more than
one gauge. Agreement narrows the uncertainty without removing it; disagreement is the more
informative result. Second, the framework needs enough points for field significance to be
meaningful, and its definitions assume a unimodal regime; in bimodal regions, such as southern
Côte d'Ivoire, onset and end definitions must be adapted to two seasons, and a reanalysis showed
timing biases there (Dunning et al., 2016). Third, the classification thresholds are choices; other thresholds would move some parameters
between classes, which is why they are stated explicitly.

The framework is likely to fail where satellite rainfall estimates themselves are poor, such as
highlands, where trends from a satellite product lacking gauge calibration were found doubtful
(Sanogo et al., 2015), and where both products are calibrated against the same few gauges, which
would make their agreement artificial.

### 5.6 Limitations

The study has no rain-gauge or field data for the region after 2000, and therefore no independent
check of which satellite product is closer to the truth for rainfall frequency and dry spells.
CHIRPS and TAMSAT share their main input (Section 5.5). The 25 points follow the grid of the
weather-model dataset and are not independent samples; field significance accounts for their
spatial correlation, but the point count overstates the effective sample size. Crop parameters
(cycle length, water requirements, success criteria) come from the literature and have not been
calibrated with local yields; the success criterion considers water only, not soil fertility,
pests or labour. The end of season is sensitive to the available water capacity (−17 to +14 days
for ±50 %), which was estimated from SoilGrids and pedotransfer functions without local
measurement. ETo for 1983 is climatological, because POWER radiation data start in 1984. The
cross-validation of the weather-model correction used earlier indicator definitions for onset, end
and season length (Table S2); this does not affect the rainfall rows on which the conclusion rests.
Finally, the windows are climatological: they say when sowing has succeeded most often, not when to
sow in a given year, which would require seasonal or sub-seasonal forecasts.

## 6. Conclusion

This study tested which seasonal rainfall parameters and trends can be trusted in northwestern
Côte d'Ivoire, a Sudanian savanna where the rain-gauge network almost disappeared after 2000, by
classifying each of them as robust, indicative or unreliable.

Four conclusions follow. First, the weather-model dataset could not be used for rainfall: it
produced too many light-rain days and drifted over time, and statistical correction did not remove
the drift. Second, mean onset and end dates, season length and rainfall totals are robust, whereas
rainy days, dry spells and rainfall intensity depend on the satellite product; for dry spells, the
two products differ by almost a factor of two. Third, only the increase in annual rainfall since
1983 is a robust trend, and it reflects a recovery from the dry 1980s, concentrated before 2000,
rather than a steady change. The later end of season and the decrease in dry spells are
indicative; the onset trend is unreliable. Fourth, sowing windows can be recommended at regional
scale — from late May to the end of July for maize, to mid-July for upland rice and to early June
for cotton with the standard onset threshold — but are uncertain at 7 to 9 of the 25 points, where
the two satellite products disagree.

For users of agro-climatic information in regions with few gauges, the main lesson is to report
the dataset dependence of each result rather than a single estimate. Dry-spell statistics and
point-level trends from one product, without multiple-testing control, should not be used as a
basis for advice. The next steps are validation against the few station records that exist and the use of seasonal
forecasts to move from climatological windows to advice for a given year.


## Acknowledgements

We thank the Climate Hazards Center (CHIRPS), the TAMSAT group at the University of Reading
(TAMSAT v3.1 and the regridded CHIRPS series), the Global Precipitation Climatology Centre of the
Deutscher Wetterdienst (GPCC), the NASA Langley Research Center POWER project, ISRIC – World Soil
Information (SoilGrids) and the geoBoundaries project (administrative boundaries, CC BY 4.0) for
making their data openly available. During the preparation of this work the authors used Claude (Anthropic) to write and run the
processing and analysis code, search and verify the literature, produce the figures and draft the
manuscript text in English. The authors checked the code outputs, verified every reference against its
source and revised the text; they take full responsibility for the content of the article.

## Conflict of interest statement

The authors declare no conflict of interest.

## Funding statement

This research did not receive any specific grant from funding agencies in the public, commercial
or not-for-profit sectors.

## Permission to reproduce material from other sources

No material is reproduced from other sources. Administrative boundaries in Figure 1 are from
geoBoundaries (CC BY 4.0).

## Author contributions

**Bi Vami Hermann N'Guessan**: Conceptualization; Methodology; Software; Formal analysis;
Investigation; Data curation; Visualization; Writing – original draft; Writing – review & editing.
**Kouadio Justin Konan**: Validation; Writing – review & editing. **Djaha Levix Nadir Koffi**:
Visualization; Writing – review & editing. **Mahaman Bachir Saley**: Writing – review & editing.

## Data availability statement

CHIRPS v2.0 and TAMSAT v3.1 daily rainfall regridded to 0.25° were obtained from the TAMSAT
data server (https://gws-access.jasmin.ac.uk/public/tamsat/). GPCC Full Data Monthly v2022 is
available at https://doi.org/10.5676/DWD_GPCC/FD_M_V2022_050. NASA POWER daily data were obtained
from https://power.larc.nasa.gov and SoilGrids 2.0 from https://soilgrids.org. The meteoblue weather-model data are commercial and cannot be redistributed under the provider's
licence; they can be purchased from meteoblue AG (https://www.meteoblue.com).
The analysis scripts, the derived seasonal parameters for the 25 points and the web application
are archived on Zenodo (version 1.0.1, https://doi.org/10.5281/zenodo.25014096) and maintained at
https://github.com/vamihermann17-pixel/semis-nord-ouest.

## Supporting information

Additional supporting information can be found online in the Supporting Information section at
the end of this article. **Table S1.** Strict trend tests for the thirteen parameters, CHIRPS and
TAMSAT. **Table S2.** Cross-validation of the statistical correction of weather-model rainfall.
**Table S3.** Trends by start year. **Figure S1.** ETo from the weather-model dataset and from
NASA POWER. **Figure S2.** Sen slopes of six parameters at each point. **Figure S3.** Mean monthly
rainfall.


## References

Agoungbome, S.M.D., ten Veldhuis, M.C. and van de Giesen, N. (2023) Optimal Sowing Windows under Rainfall Variability in Rainfed Agriculture in West Africa. *Agronomy*, 13(1), 167. https://doi.org/10.3390/agronomy13010167

Allen, R.G., Pereira, L.S., Raes, D. and Smith, M. (1998) *Crop evapotranspiration: guidelines for computing crop water requirements*. FAO Irrigation and Drainage Paper 56. Rome: FAO.

Amekudzi, L., Yamba, E., Preko, K., Asare, E., Aryee, J., Baidu, M. and Codjoe, S. (2015) Variabilities in Rainfall Onset, Cessation and Length of Rainy Season for the Various Agro-Ecological Zones of Ghana. *Climate*, 3(2), 416–434. https://doi.org/10.3390/cli3020416

Ati, O.F., Stigter, C.J. and Oladipo, E.O. (2002) A comparison of methods to determine the onset of the growing season in northern Nigeria. *International Journal of Climatology*, 22(6), 731–742. https://doi.org/10.1002/joc.712

Bagiliko, J., Stern, D., Ndanguza, D. and Torgbor, F.F. (2025) Validation of satellite and reanalysis rainfall products against rain gauge observations in Ghana and Zambia. *Theoretical and Applied Climatology*, 156(5), 241. https://doi.org/10.1007/s00704-025-05462-7

Becker, A., Finger, P., Meyer-Christoffer, A., Rudolf, B., Schamm, K., Schneider, U. and Ziese, M. (2013) A description of the global land-surface precipitation data products of the Global Precipitation Climatology Centre with sample applications including centennial (trend) analysis from 1901–present. *Earth System Science Data*, 5(1), 71–99. https://doi.org/10.5194/essd-5-71-2013

Benjamini, Y. and Hochberg, Y. (1995) Controlling the False Discovery Rate: A Practical and Powerful Approach to Multiple Testing. *Journal of the Royal Statistical Society Series B: Statistical Methodology*, 57(1), 289–300. https://doi.org/10.1111/j.2517-6161.1995.tb02031.x

Boyard-Micheau, J., Camberlin, P., Philippon, N. and Moron, V. (2013) Regional-Scale Rainy Season Onset Detection: A New Approach Based on Multivariate Analysis. *Journal of Climate*, 26(22), 8916–8928. https://doi.org/10.1175/jcli-d-12-00730.1

Dai, A. (2006) Precipitation Characteristics in Eighteen Coupled Climate Models. *Journal of Climate*, 19(18), 4605–4630. https://doi.org/10.1175/jcli3884.1

Dekoula, C.S., Kouame, B., N’Goran, K.E., Ehounou, J.N., Yao, G.F., Kassin, K.E., Kouakou, J.B., N’Guessan, A.E.B. and Soro, N. (2019) Variabilité des descripteurs pluviométriques intrasaisonniers à impact agricole dans le bassin cotonnier de Côte d’Ivoire : cas des zones de Boundiali, Korhogo et Ouangolodougou. *Journal of Applied Biosciences*, 130(1), 13199. https://doi.org/10.4314/jab.v130i1.7

Dinku, T., Funk, C., Peterson, P., Maidment, R., Tadesse, T., Gadain, H. and Ceccato, P. (2018) Validation of the CHIRPS satellite rainfall estimates over eastern Africa. *Quarterly Journal of the Royal Meteorological Society*, 144(S1), 292–312. https://doi.org/10.1002/qj.3244

Dinku, T. (2019) Challenges with availability and quality of climate data in Africa. In: Melesse, A.M., Abtew, W. and Senay, G. (Eds.) *Extreme Hydrology and Climate Variability*. Amsterdam: Elsevier, pp. 71–80. https://doi.org/10.1016/b978-0-12-815998-9.00007-5

Dunning, C.M., Black, E.C.L. and Allan, R.P. (2016) The onset and cessation of seasonal rainfall over Africa. *Journal of Geophysical Research: Atmospheres*, 121(19). https://doi.org/10.1002/2016jd025428

Fitzpatrick, R.G.J., Bain, C.L., Knippertz, P., Marsham, J.H. and Parker, D.J. (2015) The West African Monsoon Onset: A Concise Comparison of Definitions. *Journal of Climate*, 28(22), 8673–8694. https://doi.org/10.1175/jcli-d-15-0265.1

Funk, C., Peterson, P., Landsfeld, M., Pedreros, D., Verdin, J., Shukla, S., Husak, G., Rowland, J., Harrison, L., Hoell, A. and Michaelsen, J. (2015) The climate hazards infrared precipitation with stations—a new environmental record for monitoring extremes. *Scientific Data*, 2(1), 150066. https://doi.org/10.1038/sdata.2015.66

Garba, J.N., Diasso, U.J., Waongo, M., Sawadogo, W. and Daho, T. (2023) Performance evaluation of satellite-based rainfall estimation across climatic zones in Burkina Faso. *Theoretical and Applied Climatology*, 154(3-4), 1051–1073. https://doi.org/10.1007/s00704-023-04593-z

Gudmundsson, L., Bremnes, J.B., Haugen, J.E. and Engen-Skaugen, T. (2012) Technical Note: Downscaling RCM precipitation to the station scale using statistical transformations – a comparison of methods. *Hydrology and Earth System Sciences*, 16(9), 3383–3390. https://doi.org/10.5194/hess-16-3383-2012

Hamed, K.H. and Rao, A.R. (1998) A modified Mann-Kendall trend test for autocorrelated data. *Journal of Hydrology*, 204(1–4), 182–196. https://doi.org/10.1016/s0022-1694(97)00125-x

Hansen, J.W., Vaughan, C., Kagabo, D.M., Dinku, T., Carr, E.R., Körner, J. and Zougmoré, R.B. (2019) Climate Services Can Support African Farmers' Context-Specific Adaptation Needs at Scale. *Frontiers in Sustainable Food Systems*, 3, 21. https://doi.org/10.3389/fsufs.2019.00021

Houngnibo, M.C.M., Minoungou, B., Traore, S.B., Maidment, R.I., Alhassane, A. and Ali, A. (2023) Validation of high-resolution satellite precipitation products over West Africa for rainfall monitoring and early warning. *Frontiers in Climate*, 5, 1185754. https://doi.org/10.3389/fclim.2023.1185754

Konaté, D., Didi, S.R., Dje, K.B., Diedhiou, A., Kouassi, K.L., Kamagate, B., Paturel, J.E., Coulibaly, H.S.J.P., Kouadio, C.A.K. and Coulibaly, T.J.H. (2023) Observed Changes in Rainfall and Characteristics of Extreme Events in Côte d’Ivoire (West Africa). *Hydrology*, 10(5), 104. https://doi.org/10.3390/hydrology10050104

Kouadio, K., Yoroba, F., Kouassi, B.K., Diawara, A., Toure, N.E., Diedhiou, A., Bamba, A., Tiemoko, D.T., Yapo, A.L.M., Soro, W.N., Salifou, I.T. and Odoulami, R.C. (2026) Sensitivity of rainy-season onset diagnostics to definition choice in a West African climatic transition zone: case of Lamto (Côte d’Ivoire). *Frontiers in Climate*, 8, 1793665. https://doi.org/10.3389/fclim.2026.1793665

Kouakou, C., Paturel, J.E., Satgé, F., Tramblay, Y., Defrance, D. and Rouché, N. (2023) Comparison of gridded precipitation estimates for regional hydrological modeling in West and Central Africa. *Journal of Hydrology: Regional Studies*, 47, 101409. https://doi.org/10.1016/j.ejrh.2023.101409

Lebel, T. and Ali, A. (2009) Recent trends in the Central and Western Sahel rainfall regime (1990–2007). *Journal of Hydrology*, 375(1–2), 52–64. https://doi.org/10.1016/j.jhydrol.2008.11.030

Liebmann, B., Bladé, I., Kiladis, G.N., Carvalho, L.M.V., Senay, G.B., Allured, D., Leroux, S. and Funk, C. (2012) Seasonality of African Precipitation from 1996 to 2009. *Journal of Climate*, 25(12), 4304–4322. https://doi.org/10.1175/jcli-d-11-00157.1

Livezey, R.E. and Chen, W.Y. (1983) Statistical Field Significance and its Determination by Monte Carlo Techniques. *Monthly Weather Review*, 111(1), 46–59. https://doi.org/10.1175/1520-0493(1983)111<0046:sfsaid>2.0.co;2

Macharia, D., Fankhauser, K., Selker, J.S., Neff, J.C. and Thomas, E.A. (2022) Validation and intercomparison of satellite-based rainfall products over Africa with TAHMO in-situ rainfall observations. *Journal of Hydrometeorology*. https://doi.org/10.1175/jhm-d-21-0161.1

Maidment, R.I., Allan, R.P. and Black, E. (2015) Recent observed and simulated changes in precipitation over Africa. *Geophysical Research Letters*, 42(19), 8155–8164. https://doi.org/10.1002/2015gl065765

Maidment, R.I., Grimes, D., Black, E., Tarnavsky, E., Young, M., Greatrex, H., Allan, R.P., Stein, T., Nkonde, E., Senkunda, S. and Alcántara, E.M.U. (2017) A new, long-term daily satellite-based rainfall dataset for operational monitoring in Africa. *Scientific Data*, 4(1), 170063. https://doi.org/10.1038/sdata.2017.63

Mann, H.B. (1945) Nonparametric Tests Against Trend. *Econometrica*, 13(3), 245–259. https://doi.org/10.2307/1907187

Marteau, R., Sultan, B., Moron, V., Alhassane, A., Baron, C. and Traoré, S.B. (2011) The onset of the rainy season and farmers’ sowing strategy for pearl millet cultivation in Southwest Niger. *Agricultural and Forest Meteorology*, 151(10), 1356–1369. https://doi.org/10.1016/j.agrformet.2011.05.018

Mendes, O., Correia, E. and Fragoso, M. (2025) Variability and trends of the rainy season in West Africa with a special focus on Guinea-Bissau. *Theoretical and Applied Climatology*, 156(5), 242. https://doi.org/10.1007/s00704-025-05471-6

Nicholson, S.E. (2005) On the question of the “recovery” of the rains in the West African Sahel. *Journal of Arid Environments*, 63(3), 615–641. https://doi.org/10.1016/j.jaridenv.2005.03.004

Nicholson, S.E., Fink, A.H. and Funk, C. (2018) Assessing recovery and change in West Africa's rainfall regime from a 161‐year record. *International Journal of Climatology*, 38(10), 3770–3786. https://doi.org/10.1002/joc.5530

Pettitt, A.N. (1979) A Non-Parametric Approach to the Change-Point Problem. *Applied Statistics*, 28(2), 126–135. https://doi.org/10.2307/2346729

Poggio, L., de Sousa, L.M., Batjes, N.H., Heuvelink, G.B.M., Kempen, B., Ribeiro, E. and Rossiter, D. (2021) SoilGrids 2.0: producing soil information for the globe with quantified spatial uncertainty. *SOIL*, 7(1), 217–240. https://doi.org/10.5194/soil-7-217-2021

Sanogo, S., Fink, A.H., Omotosho, J.A., Ba, A., Redl, R. and Ermert, V. (2015) Spatio‐temporal characteristics of the recent rainfall recovery in West Africa. *International Journal of Climatology*, 35(15), 4589–4605. https://doi.org/10.1002/joc.4309

Satgé, F., Defrance, D., Sultan, B., Bonnet, M.P., Seyler, F., Rouché, N., Pierron, F. and Paturel, J.E. (2020) Evaluation of 23 gridded precipitation datasets across West Africa. *Journal of Hydrology*, 581, 124412. https://doi.org/10.1016/j.jhydrol.2019.124412

Saxton, K.E. and Rawls, W.J. (2006) Soil Water Characteristic Estimates by Texture and Organic Matter for Hydrologic Solutions. *Soil Science Society of America Journal*, 70(5), 1569–1578. https://doi.org/10.2136/sssaj2005.0117

Schmidli, J., Frei, C. and Vidale, P.L. (2006) Downscaling from GCM precipitation: a benchmark for dynamical and statistical downscaling methods. *International Journal of Climatology*, 26(5), 679–689. https://doi.org/10.1002/joc.1287

Schneider, U., Becker, A., Finger, P., Meyer-Christoffer, A., Ziese, M. and Rudolf, B. (2014) GPCC's new land surface precipitation climatology based on quality-controlled in situ data and its role in quantifying the global water cycle. *Theoretical and Applied Climatology*, 115(1–2), 15–40. https://doi.org/10.1007/s00704-013-0860-x

Sen, P.K. (1968) Estimates of the Regression Coefficient Based on Kendall's Tau. *Journal of the American Statistical Association*, 63(324), 1379–1389. https://doi.org/10.1080/01621459.1968.10480934

Sivakumar, M.V.K. (1988) Predicting rainy season potential from the onset of rains in Southern Sahelian and Sudanian climatic zones of West Africa. *Agricultural and Forest Meteorology*, 42(4), 295–305. https://doi.org/10.1016/0168-1923(88)90039-1

Stephens, G.L., L'Ecuyer, T., Forbes, R., Gettelman, A., Golaz, J., Bodas‐Salcedo, A., Suzuki, K., Gabriel, P. and Haynes, J. (2010) Dreary state of precipitation in global models. *Journal of Geophysical Research: Atmospheres*, 115(D24), 2010JD014532. https://doi.org/10.1029/2010jd014532

Stern, R.D., Dennett, M.D. and Garbutt, D.J. (1981) The start of the rains in West Africa. *Journal of Climatology*, 1(1), 59–68. https://doi.org/10.1002/joc.3370010107

Timité, N., Kouakou, A.T.M., Bamba, I., Barima, Y.S.S. and Bogaert, J. (2022) Climate Variability in the Sudanian Zone of Côte d’Ivoire: Weather Observations, Perceptions, and Adaptation Strategies of Farmers. *Sustainability*, 14(16), 10410. https://doi.org/10.3390/su141610410

Washington, R., Harrison, M., Conway, D., Black, E., Challinor, A., Grimes, D., Jones, R., Morse, A., Kay, G. and Todd, M. (2006) African Climate Change: Taking the Shorter Route. *Bulletin of the American Meteorological Society*, 87(10), 1355–1366. https://doi.org/10.1175/bams-87-10-1355

Wilks, D.S. (2016) “The Stippling Shows Statistically Significant Grid Points”: How Research Results are Routinely Overstated and Overinterpreted, and What to Do about It. *Bulletin of the American Meteorological Society*, 97(12), 2263–2273. https://doi.org/10.1175/bams-d-15-00267.1


## Figure captions

**Figure 1.** Study area and analysis points. Shading of the points: mean annual rainfall from
CHIRPS, 1983–2024. Grey lines: second-level administrative units (regions; geoBoundaries ADM2);
black line: national border of Côte d'Ivoire. Two points (P8, P9) lie in Mali. Inset: location
in Côte d'Ivoire. Coordinates in WGS 84 (EPSG:4326).

**Figure 2.** Workflow of the study: rainfall, ETo and soil data; computation of the thirteen
seasonal parameters; four robustness checks; classification of each result; sowing windows and
web application.

**Figure 3.** Weather-model rainfall compared with CHIRPS, mean of the 25 points, 1983–2024:
(a) annual rainfall; (b) rainy days (≥ 1 mm) between onset and end of season; (c) dry spells of
at least 7 days per season.

**Figure 4.** Mean seasonal parameters at the 25 points, CHIRPS rainfall and NASA POWER ETo,
1983–2024. Darker shading indicates higher values (later dates in a and b).

**Figure 5.** Agreement between CHIRPS and TAMSAT. (a) Mean number of days per year with at least
1 mm and at least 20 mm of rainfall (regional mean). (b–f) Mean value of each parameter at each of
the 25 points over 1983–2024, TAMSAT against CHIRPS; dashed line: 1:1. The mean difference
(TAMSAT − CHIRPS) and the correlation between point means are given in each panel.

**Figure 6.** Sensitivity to the fifteen definition variants (one change at a time; shaded row:
reference). (a) Difference of the regional mean of onset, end, length and rainy days from the
reference; (b) regional mean of dry spells of at least 7 days and of false starts; (c) Sen slope of
the regional series of onset, end and seasonal rainfall (filled symbols: Mann–Kendall p < 0.05).

**Figure 7.** Regional series (mean of the 25 points), 1983–2024, from CHIRPS (black, dotted Sen
line) and TAMSAT (grey, dashed Sen line). Legends give the Sen slope per decade and the p-value of
the modified Mann–Kendall test (Hamed–Rao).

**Figure 8.** Comparison with the gauge-only GPCC dataset. (a) Annual rainfall, mean of the 25
points (GPCC: value of the 0.5° cell containing each point), 1983–2020; the legend gives Sen slopes
for 1983–2000 and 2001–2020. (b) Mean monthly number of gauges used by GPCC in the cells of the
points and in the 7–12.5° N, 10–4.5° W box.

**Figure 9.** Probability of sowing success and probability that the season has started, by sowing
date, regional mean, onset threshold 20 mm in 3 days, with CHIRPS (solid) and TAMSAT (dashed), for
maize, upland rice and cotton. Thick bars: recommended sowing window (success ≥ 80 % and season
started in ≥ 80 % of years). Dotted line: 80 %.
