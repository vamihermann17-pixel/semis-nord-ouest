# Draft — Section 1 (Introduction)

*Working draft for author review, 9 December 2026. Author–date citations; DOIs in
`phase2_revue_litterature.md`. References marked † have no abstract available online and were
checked on metadata only (see the verification note at the end).*

---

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
2005†; Lebel and Ali, 2009†), and the recovery remains incomplete in the west of the region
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

---

### Verification note (for the author; not part of the manuscript)

- **Claims not drawn from the literature**: none of the study's own numbers appear in the
  Introduction; the network collapse in GPCC (about 100 gauges before 2000, 2–7 afterwards) is a
  result (Section 4.4) and is kept out of the Introduction on purpose.
- **Abstracts read on 9 December 2026 (OpenAlex)** for the references previously checked on
  metadata only: Maidment et al. 2015 (spurious variability linked to gauge density — the sentence
  was rewritten to match), Dai 2006 and Stephens et al. 2010 (models rain too often and too
  lightly), Ati et al. 2002 and Fitzpatrick et al. 2015 (definitions give different onsets),
  Wilks 2016 (multiple testing, FDR), Nicholson et al. 2018 (no full recovery; recovery greater in
  the east than in the west). All support the sentences in which they are cited.
- **Still marked †** (no abstract online): Nicholson 2005 and Lebel and Ali 2009, cited for the
  general "recovery" debate that their titles name. Read the first page before submission, or
  drop them: Nicholson et al. 2018 alone supports the sentence.
- **Not cited on purpose**: Camara et al. (2025) and Kpan et al. (2026), from journals flagged as
  low-standard in the review; to be discussed only if a reviewer raises them.
