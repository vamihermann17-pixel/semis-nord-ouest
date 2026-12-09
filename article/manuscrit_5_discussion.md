# Draft — Section 5 (Discussion)

*Working draft for author review, 9 December 2026. Author–date citations; DOIs in
`phase2_revue_litterature.md`. Every reference cited here had its abstract read (Consensus or
OpenAlex) before it was cited for a specific claim. Numbers are those of Section 4.*

---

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

---

### Notes for the author (not part of the manuscript)

- **Abstracts read for this section** (OpenAlex, 9 December 2026): Konaté et al. 2023, Timité et
  al. 2022, Dekoula et al. 2019, Mendes et al. 2025, Dunning et al. 2016, Boyard-Micheau et al.
  2013, Sanogo et al. 2015, Garba et al. 2023, Agoungbome et al. 2023, Maidment et al. 2017, plus
  those of the Introduction.
- **Konaté et al. 2023**: their abstract states both that the north had shorter dry spells in the
  dry period and that Côte d'Ivoire is "experiencing dry spells that are increasing in frequency
  and length". The text above separates the two; a reviewer from SODEXAM may still raise it.
- **Sanogo et al. 2015**: their retreat trend (+2 days per decade) is for the Sahel, not the Guinea
  Coast or our Sudanian zone; it is cited for the sign only.
- **Agoungbome et al. 2023** was also cited in the Marahoué article: reworded here, no shared text.
- **Panthou et al. 2014** (fewer rainy days, more extremes in the Sahel) is not cited: intensity
  was field-significant in CHIRPS only and is not classified; citing it would overstate our result.
- **Statements that go beyond the data, removed on purpose**: any claim that CHIRPS or TAMSAT is
  "better" here; any attribution of the recovery to a cause.
