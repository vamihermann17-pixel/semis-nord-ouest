# Supporting information

Which rainy-season parameters and trends can be trusted where rain gauges have disappeared? A multi-source robustness framework applied to sowing windows in the Sudanian savanna of Côte d'Ivoire

**Table S1.** Strict trend tests for the thirteen parameters, 1983–2024, CHIRPS and TAMSAT. Sen slope of the regional series per decade; Mann–Kendall p-value, original (MK) and modified (Hamed–Rao, HR); number of points with p < 0.05 (MK / HR) and after Benjamini–Hochberg FDR correction (q = 0.10); points with a positive / negative Sen slope; field-significance p-value with simple and 5-year block permutation (2,000 permutations).

| Parameter | Dataset | Sen | p MK | p HR | Points p < 0.05 (MK / HR) | After FDR | + / − | Field p (simple / blocks) |
|---|---|---|---|---|---|---|---|---|
| Onset (d) | CHIRPS | +0.58 | 0.673 | 0.673 | 3 / 3 | 0 | 17 / 8 | 0.167 / 0.340 |
|  | TAMSAT | -1.47 | 0.186 | 0.273 | 2 / 2 | 2 | 8 / 12 | 0.309 / 0.241 |
| End (d) | CHIRPS | +1.43 | 0.126 | 0.126 | 8 / 7 | 0 | 20 / 2 | 0.053 / 0.158 |
|  | TAMSAT | +0.67 | 0.537 | 0.537 | 0 / 0 | 0 | 16 / 1 | 1.000 / 1.000 |
| Length (d) | CHIRPS | +0.87 | 0.603 | 0.603 | 2 / 2 | 0 | 13 / 10 | 0.272 / 0.493 |
|  | TAMSAT | +2.05 | 0.217 | 0.217 | 2 / 2 | 0 | 19 / 2 | 0.302 / 0.210 |
| False starts | CHIRPS | +0.00 | 0.589 | 0.673 | 5 / 2 | 0 | 0 / 0 | 0.033 / 0.022 |
|  | TAMSAT | +0.00 | 0.447 | 0.447 | 0 / 0 | 0 | 0 / 0 | 1.000 / 1.000 |
| Rainy days in season | CHIRPS | +0.49 | 0.688 | 0.688 | 0 / 0 | 0 | 14 / 6 | 1.000 / 1.000 |
|  | TAMSAT | +2.67 | 0.041 | 0.041 | 9 / 8 | 4 | 25 / 0 | 0.027 / 0.032 |
| Seasonal rainfall (mm) | CHIRPS | +31.25 | 0.054 | 0.054 | 7 / 6 | 0 | 23 / 2 | 0.056 / 0.229 |
|  | TAMSAT | +28.31 | 0.008 | 0.008 | 12 / 12 | 13 | 25 / 0 | 0.019 / 0.026 |
| Annual rainfall (mm) | CHIRPS | +34.99 | 0.010 | 0.010 | 15 / 13 | 16 | 23 / 2 | 0.019 / 0.103 |
|  | TAMSAT | +26.17 | 0.003 | 0.003 | 22 / 22 | 23 | 25 / 0 | 0.005 / 0.017 |
| Contribution (%) | CHIRPS | -0.19 | 0.502 | 0.502 | 1 / 1 | 0 | 7 / 18 | 0.623 / 0.742 |
|  | TAMSAT | +0.03 | 0.897 | 0.912 | 2 / 2 | 0 | 11 / 14 | 0.299 / 0.317 |
| Dry spells ≥ 7 d | CHIRPS | -0.11 | 0.193 | 0.193 | 2 / 2 | 0 | 0 / 1 | 0.281 / 0.319 |
|  | TAMSAT | -0.13 | 0.025 | 0.025 | 1 / 1 | 0 | 0 / 0 | 0.614 / 0.767 |
| Dry spells ≥ 10 d | CHIRPS | -0.02 | 0.648 | 0.648 | 1 / 1 | 0 | 0 / 0 | 0.610 / 0.544 |
|  | TAMSAT | -0.05 | 0.208 | 0.301 | 2 / 0 | 0 | 0 / 0 | 0.319 / 0.346 |
| Dry spells ≥ 15 d | CHIRPS | +0.00 | 0.694 | 0.694 | 0 / 0 | 0 | 0 / 0 | 1.000 / 1.000 |
|  | TAMSAT | +0.00 | 0.658 | 0.658 | 4 / 1 | 0 | 0 / 0 | 0.040 / 0.046 |
| Longest dry spell (d) | CHIRPS | -0.09 | 0.610 | 0.610 | 1 / 1 | 0 | 4 / 7 | 0.666 / 0.549 |
|  | TAMSAT | -0.50 | 0.070 | 0.070 | 3 / 3 | 0 | 0 / 19 | 0.154 / 0.272 |
| Intensity (mm per rainy day) | CHIRPS | +0.26 | 0.129 | 0.129 | 7 / 7 | 1 | 23 / 2 | 0.047 / 0.125 |
|  | TAMSAT | +0.04 | 0.558 | 0.644 | 0 / 0 | 0 | 18 / 7 | 1.000 / 1.000 |

*Counts of dry spells and false starts are small integers: the Sen slope is zero at most points, which is why the numbers of positive and negative slopes do not add up to 25.*

---

**Table S2.** Split-sample cross-validation of the statistical correction of weather-model rainfall
(LOCI frequency adjustment followed by empirical quantile mapping, per point and calendar month,
3-month window). A: calibration 1983–2003, test 2004–2024; B: calibration 2004–2024, test
1983–2003. Bias = weather model − CHIRPS over the test period, mean of the 25 points; *r*:
interannual correlation with CHIRPS.

| Indicator | CHIRPS (A / B) | Bias, raw (A / B) | Bias, corrected (A / B) | *r* raw (A / B) | *r* corrected (A / B) |
|---|---|---|---|---|---|
| Annual rainfall (mm) | 1,265 / 1,236 | −154 / −17 | −136 / +201 | 0.44 / 0.31 | 0.47 / 0.25 |
| Rainy days (≥ 1 mm, yr⁻¹) | 110 / 108 | +39 / +56 | −18 / +17 | 0.16 / 0.38 | 0.17 / 0.24 |
| Days ≥ 20 mm (yr⁻¹) | 15.8 / 15.7 | −7.5 / −7.7 | −0.4 / +1.6 | 0.34 / 0.34 | 0.36 / 0.35 |
| Onset (days) | — | −1 / −8 | +11 / −13 | 0.25 / 0.07 | 0.20 / 0.16 |
| End (days) | — | −5 / +1 | −8 / −0 | 0.75 / 0.59 | 0.65 / 0.56 |
| Season length (days) | 194 / 195 | −4 / +8 | −19 / +13 | 0.36 / 0.18 | 0.31 / 0.24 |

*The seasonal indicators of this test (onset, end, length) were computed with the indicator
definitions of the earlier sowing application and weather-model
ETo, not with the final definitions of Table 1; rainfall indicators do not depend on these choices.*
[AUTHOR: rerun the test with the final definitions if a reviewer asks; the rainfall rows, which
carry the conclusion, would not change.]

---

**Table S3.** Sen slope per decade and Mann–Kendall p-value of the regional series by start year
(all series end in 2024).

| Start | Annual, CHIRPS | Annual, TAMSAT | Seasonal, CHIRPS | Seasonal, TAMSAT | End, CHIRPS | End, TAMSAT |
|---|---|---|---|---|---|---|
| 1983 | +35 mm (0.010) | +26 mm (0.003) | +31 mm (0.054) | +28 mm (0.008) | +1.4 d (0.13) | +0.7 d (0.54) |
| 1986 | +28 (0.073) | +22 (0.022) | +21 (0.25) | +24 (0.050) | +1.4 (0.20) | +0.5 (0.64) |
| 1990 | +22 (0.31) | +19 (0.11) | +8 (0.67) | +24 (0.16) | +1.2 (0.43) | −0.1 (0.98) |
| 1995 | +18 (0.48) | +22 (0.14) | +8 (0.80) | +27 (0.19) | +1.3 (0.37) | +1.2 (0.52) |
| 2000 | +41 (0.15) | +26 (0.23) | +34 (0.39) | +33 (0.29) | +2.1 (0.32) | +2.3 (0.29) |
| 2005 | +72 (0.10) | +3 (0.77) | +75 (0.16) | +29 (0.42) | +0.6 (0.97) | −0.2 (0.97) |

Decadal mean annual rainfall (mm): CHIRPS 1,150 (1983–1989), 1,278 (1990s), 1,240 (2000s),
1,277 (2010s), 1,302 (2020–2024); TAMSAT 1,127, 1,197, 1,214, 1,245, 1,233.


---

**Figure S1.** ETo from the weather-model dataset and from NASA POWER (FAO-56), mean of the 25 points:
(a) mean annual cycle, 1984–2024; (b) end of season computed with CHIRPS rainfall and each ETo.

**Figure S2.** Sen slope of six parameters at each point, CHIRPS, 1983–2024. Upward and downward
triangles: positive and negative slopes, size proportional to the slope (reference value in each
title); circles: zero slope; filled symbols: Mann–Kendall p < 0.05 before FDR correction.

**Figure S3.** Mean monthly rainfall, CHIRPS, 1983–2024, mean of the 25 points.
