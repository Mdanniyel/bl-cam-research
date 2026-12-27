# Pulsation and Light-Curve Analysis of the SX Phoenicis Variable BL Cam and Comparison Stars

**Hebrew Parallel Version:** [`paper/draft.md`](draft.md)  
**Document Type:** Undergraduate Astronomy Paper Draft (reproducible, strictly grounded in real downloaded data)  
**Generated Date:** `2026-12-27` (`outputs/metrics.json`)

---

## Abstract

<!-- source: outputs/metrics.json -->
<!-- source: data/processed/comparison_summary.csv -->
We present a reproducible, data-grounded photometric and preliminary asteroseismic analysis of the field SX Phoenicis pulsating variable star **BL Camelopardalis (`BL Cam`, `TIC 392774261`)** in comparison with two other SX Phe pulsators (**`SX Phe`** and **`CY Aqr`**). All results rely exclusively on real observations retrieved from MAST/TESS (`120.0 s` SPOC cadence, `PDCSAP_FLUX`), IRSA/ZTF (`g`-band, `2,655.78 d` baseline), and the Gaia DR3 / TIC v8 catalogs, paired with a verified arXiv bibliographic index (`13` entries).

A Lomb-Scargle periodogram of `BL Cam`'s TESS Sector 19 light curve (`N = 16,730` points with `QUALITY == 0`) yields a dominant pulsation frequency of `f0 = 25.57636 d⁻¹` (`P0 = 0.039099 d = 56.302 min`) with a sinusoidal semi-amplitude of `94.71 mmag` (`FAP ≈ 0`, `P99−P01 = 221.07 mmag`). This dominant frequency is independently recovered in ZTF `g`-band photometry (`N = 536`, `f0 = 25.576822 d⁻¹`, `FAP = 8.09 × 10⁻²⁹²`), producing a sharp asymmetric phase-folded light curve over `7.27` years when folded at ZTF's own best frequency. Preliminary iterative pre-whitening (`preliminary_unverified`) recovers the `2f0` (`51.15668 d⁻¹`) and `3f0` (`76.73567 d⁻¹`) harmonics, two independent frequency candidates (`25.25019 d⁻¹` and `46.39112 d⁻¹`), and a combination-frequency candidate (`comb_candidate(f1+f3)` at `50.82918 d⁻¹`). Gaia DR3 parameters are complete for all 6 targets, including `BL Cam` (`[M/H] = -2.16`, `RUWE = 1.551`). A linear ephemeris check across `597` TESS maxima gives `O−C` residuals with `RMS = 48.87 s` over `24.91 d`, which is too short to constrain the multi-year binary orbits reported in the literature. Remaining caveats—including partial crowding (`CROWDSAP = 0.8562`), single-sector TESS coverage, and missing ZTF `r`-band data—are audited explicitly in [`paper/limitations.md`](limitations.md).

---

## 1. Introduction & Target Context

### 1.1 SX Phoenicis and δ Scuti Variable Stars
<!-- source: literature/references.bib -->
SX Phoenicis (SX Phe) variables are short-period pulsating stars physically analogous to δ Scuti (δ Sct) stars, but belonging to Population II with low metallicities and old galactic ages [@szewczuk2026_9076]. Comparing pulsation frequencies, period changes, and light-curve morphology across SX Phe and δ Sct stars provides a valuable test bed for stellar structure, evolution, and pulsation driving inside the classical instability strip [@breger1998_2076; @antoci2019_2018; @ziaali2025_6780].

### 1.2 BL Camelopardalis (BL Cam / GD 428)
<!-- source: literature/sources.md -->
<!-- source: literature/references.bib -->
`BL Cam` (also designated `GD 428`, `TIC 392774261`) is one of the few SX Phe stars found in the Galactic field outside globular clusters, and the most metal-poor known among field SX Phe pulsators [@szewczuk2026_9076]. Previous photometric and spectroscopic studies established a dominant pulsation period near `56.3 min` accompanied by a rich multiperiodic oscillation spectrum [@alvarez2011_3070; @zong2019_2557; @abdelsabour2022_5080]. Long-term `O−C` timing studies have repeatedly proposed that `BL Cam` resides in a binary or hierarchical triple system [@fauvaud2010_2748; @szewczuk2026_9076], although proposed orbital periods and eccentricities vary substantially across the literature.

### 1.3 Comparison Stars
<!-- source: data/processed/comparison_summary.csv -->
<!-- source: data/processed/gaia_summary.csv -->
Five comparison stars were selected to place `BL Cam` in broader observational context: `SX Phe`, `CY Aqr`, `DY Peg`, `XX Cyg`, and `AI Vel`. Prior studies highlight `CY Aqr` as a triple system with twin companions [@lian2025_4189], `XX Cyg` as an SX Phe pulsator showing harmonic amplitude and frequency variations [@niu2023_9477], and `AI Vel` as a prototype high-amplitude δ Scuti (HADS) star [@walczak2026_4796]. In this repository, TESS SPOC light curves were downloaded and analyzed for **`SX Phe`** and **`CY Aqr`** alongside `BL Cam`, while Gaia DR3 and TIC v8 parameters were retrieved for all six targets (Table 1).

| Star | Class | `TIC ID` | Gaia DR3 `G` (mag) | Parallax (mas) | Distance (pc) | `T_eff` (K) | `log g` | `[M/H]` | `RUWE` | `contratio` (TIC) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `BL Cam` | SX Phe | `392774261` | `13.016` | `1.472 ± 0.020` | `679.13 ± 9.38` | `7416` | `4.20` | `-2.16` | `1.551` | `0.1284` |
| `SX Phe` | SX Phe | `224285325` | `7.259` | `12.052 ± 0.021` | `82.97 ± 0.14` | `7165` | `3.97` | `-2.09` | `0.973` | `0.0004` |
| `CY Aqr` | SX Phe | `422412568` | `11.001` | `2.385 ± 0.020` | `419.25 ± 3.48` | `7153` | `3.98` | `-1.97` | `0.968` | `0.0044` |
| `DY Peg` | SX Phe | `218046347` | `10.327` | `2.459 ± 0.045` | `406.71 ± 7.48` | `7207` | `3.96` | `-1.12` | `1.359` | `0.0120` |
| `XX Cyg` | SX Phe | `233310793` | `11.854` | `0.860 ± 0.017` | `1162.92 ± 23.14` | `7076` | `3.70` | `-0.56` | `1.017` | `0.1764` |
| `AI Vel` | HADS / δ Sct | `81709032` | `6.518` | `9.970 ± 0.019` | `100.30 ± 0.19` | `7188` | `3.66` | `-1.33` | `0.940` | `0.0281` |

*Table 1: Gaia DR3 and TIC v8 parameters for `BL Cam` and all five comparison stars from `data/processed/gaia_summary.csv` (`6/6` targets). `BL Cam` exhibits the lowest metallicity in the sample (`[M/H] = -2.16`) and an elevated `RUWE = 1.551` (> `1.4`), consistent with potential astrometric excess noise from unresolved multiplicity.*

---

## 2. Data & Reduction

### 2.1 Data Sources & Reproducibility Manifest
<!-- source: data/raw/manifest.json -->
All raw observations were retrieved via `src/fetch_data.py` and cataloged with retrieval timestamps and `SHA-256` checksums in `data/raw/manifest.json`. The analyzed time-series files are:
- **TESS (`MAST`, SPOC 2-min cadence):**
  - `BL Cam`: Sector 19 (`bl_cam_tess2019331140908-s0019-0000000392774261-0164-s_lc.fits`), Camera `2`, CCD `2`.
  - `SX Phe`: Sector 2 (`sx_phe_tess2018234235059-s0002-0000000224285325-0121-s_lc.fits`).
  - `CY Aqr`: Sector 42 (`cy_aqr_tess2021232031932-s0042-0000000422412568-0213-s_lc.fits`).
- **ZTF (`IRSA`, `g`-band):**
  - `BL Cam`: `data/raw/ztf/bl_cam_ztf_gr.csv` (`537` raw epochs, `536` with `catflags == 0`).

### 2.2 Quality Filtering, Time Systems, and Normalization
<!-- source: src/analyze_data.py -->
<!-- source: outputs/metrics.json -->
For TESS light curves we used `PDCSAP_FLUX`, keeping only finite, strictly positive fluxes flagged `QUALITY == 0`:
- For `BL Cam`, `16,730` of `18,052` cadences passed quality filtering (`baseline = 24.94 d`, spanning `BTJD 1816.089` to `1841.024`).
- Median cadence is `120.0 s` (`f_Nyq = 360.00 d⁻¹`), with `1` downlink gap exceeding 6 hours (`n_gaps_gt_6h = 1`).
- Flux was normalized to its median (`1,363.27 e⁻/s`) and converted to relative millimagnitudes: $\Delta T = -2.5 \log_{10}(F / F_{\rm med}) \times 1000\;\text{mmag}$.
- TESS timestamps are in `TDB` (`BTJD = BJD - 2457000`), whereas the ZTF CSV reports `hjd`. No gap filling or interpolation was applied.

---

## 3. Period & Frequency Analysis

### 3.1 TESS Light Curve and Lomb-Scargle Periodogram of BL Cam
<!-- source: outputs/metrics.json -->
<!-- source: outputs/figures/fig1_bl_cam_lightcurve.png -->
<!-- source: outputs/figures/fig2_bl_cam_periodogram_phase.png -->
Figure 1 displays the full Sector 19 light curve of `BL Cam` and a 12-hour zoom showing the sharp-rise, broad-minimum pulsation cycles. Computing a Lomb-Scargle periodogram over `0.5–150.0 d⁻¹` (Figure 2) yields:
- **Dominant frequency:** `f0 = 25.57636 d⁻¹`
- **Dominant period:** `P0 = 0.039099 d` (`56.302 min`)
- **Sinusoidal semi-amplitude:** `94.71 mmag`
- **False alarm probability (`FAP`):** `0.0` (below floating-point underflow threshold)
- **Light-curve RMS:** drops from `69.69 mmag` to `19.20 mmag` after subtracting `f0`
- **Robust peak-to-peak amplitude (`P99 − P01`):** `221.07 mmag`.

![BL Cam TESS Sector 19 light curve and 12-hour zoom](../outputs/figures/fig1_bl_cam_lightcurve.png)

![BL Cam Lomb-Scargle amplitude spectrum and phase-folded light curve](../outputs/figures/fig2_bl_cam_periodogram_phase.png)

### 3.2 Preliminary Pre-Whitening Diagnostics
<!-- source: data/processed/prewhitening_preliminary.csv -->
<!-- source: outputs/figures/fig3_bl_cam_prewhitening.png -->
> **Methodological Warning:** These results are explicitly flagged as `preliminary_unverified` because formal Monte Carlo uncertainty propagation and independent `PERIOD04` cross-checks have not yet been performed.

Table 2 lists the first 6 iterative sinusoidal pre-whitening steps (Figure 3 shows the original vs. residual amplitude spectra):

| Step | Frequency (`d⁻¹`) | Period (`min`) | Amplitude (`mmag`) | Local Noise (`mmag`) | `SNR` | Residual `RMS` (`mmag`) | Preliminary Class |
|---:|---:|---:|---:|---:|---:|---:|---|
| `1` | `25.57770` | `56.299` | `94.81` | `1.31` | `72.4` | `18.95` | `f0_dominant` |
| `2` | `51.15668` | `28.149` | `21.93` | `0.38` | `57.3` | `10.88` | `2*f0_harmonic` |
| `3` | `25.25019` | `57.029` | `5.17` | `0.27` | `18.9` | `10.25` | `independent_candidate` |
| `4` | `76.73567` | `18.766` | `3.88` | `0.12` | `31.4` | `9.88` | `3*f0_harmonic` |
| `5` | `46.39112` | `31.040` | `3.01` | `0.17` | `18.0` | `9.64` | `independent_candidate` |
| `6` | `50.82918` | `28.330` | `2.42` | `0.18` | `13.1` | `9.49` | `comb_candidate(f1+f3)` |

*Table 2: First 6 frequencies extracted in `data/processed/prewhitening_preliminary.csv`. Using a tight `±0.02 d⁻¹` tolerance and pairwise combination checks, step 6 (`50.82918 d⁻¹`) is classified as `comb_candidate(f1+f3)` (`25.57770 + 25.25019 = 50.82789 d⁻¹`). Step 3 (`25.25019 d⁻¹`) matches closely the independent frequency reported in the literature (`25.247 d⁻¹`, [@zong2019_2557]).*

![Amplitude spectrum before and after 6 preliminary pre-whitening steps](../outputs/figures/fig3_bl_cam_prewhitening.png)

### 3.3 Verification with ZTF g-band Photometry
<!-- source: outputs/metrics.json -->
<!-- source: outputs/figures/fig5_bl_cam_ztf.png -->
The ZTF `g`-band light curve (`N = 536` epochs with `catflags == 0`, baseline `2,655.78 d` from `HJD 2458312.98` to `2460968.76`) has a median magnitude of `13.366 mag` and standard deviation `0.124 mag`. A Lomb-Scargle search restricted to `20–30 d⁻¹` recovers **`f0 = 25.576822 d⁻¹`** (`P0 = 0.039098 d`, `FAP = 8.09 × 10⁻²⁹²`), in close agreement with TESS. Folding the ZTF data on **ZTF's own best frequency** (right panel of Figure 5) recovers a sharp asymmetric pulsation curve coherent over more than 7 years. Note that ZTF reports `HJD` rather than `BJD_TDB` (`UTC → TDB ≈ +69.184 s`, geometric `HJD → BJD` up to `±4 s`).

![ZTF g-band light curve and phase-folded pulsation curve for BL Cam](../outputs/figures/fig5_bl_cam_ztf.png)

---

## 4. O−C Analysis & Comparison Stars

### 4.1 Times of Maximum Light and O−C Residuals from TESS
<!-- source: data/processed/oc_residuals.csv -->
<!-- source: outputs/figures/fig4_bl_cam_oc_residuals.png -->
Using local quadratic fits around brightness maxima (minima in `ΔT`), we measured **`597`** times of maximum light over `24.91 d`. A linear ephemeris fit yields:
- `T0 = 1816.10036 BTJD`
- `P_lin = 0.03909669 d` (`56.299 min`)
- Residual scatter: **`RMS = 48.87 s`** (range `[-138.6, +142.3] s`).

![BL Cam O-C residuals from TESS Sector 19](../outputs/figures/fig4_bl_cam_oc_residuals.png)

Because light-travel-time effects (LTTE) attributed to companions in `BL Cam` span timescales from `144` days to decades [@fauvaud2010_2748; @szewczuk2026_9076], a single 25-day TESS sector cannot distinguish among published orbital solutions.

### 4.2 Comparison with `SX Phe` and `CY Aqr`
<!-- source: data/processed/comparison_summary.csv -->
<!-- source: outputs/figures/fig6_comparison_stars.png -->
Table 3 and Figure 6 compare the pulsation properties measured uniformly from TESS SPOC `120.0 s` `PDCSAP_FLUX` light curves:

| Star | Sector | `N` (`QUALITY=0`) | Baseline (`d`) | `CROWDSAP` | `f0` (`d⁻¹`) | `P0` (`min`) | `A0` (`mmag`) | `P99−P01` (`mmag`) | `RMS` (`mmag`) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `BL Cam` | `19` | `16,730` | `24.94` | `0.8562` | `25.57937` | `56.295` | `94.43` | `221.07` | `69.69` |
| `SX Phe` | `2` | `18,283` | `27.41` | `0.9996` | `18.19275` | `79.152` | `140.25` | `402.41` | `109.79` |
| `CY Aqr` | `42` | `9,603` | `22.82` | `0.9984` | `16.38297` | `87.896` | `195.86` | `472.98` | `154.95` |

*Table 3: Comparison of TESS pulsation metrics from `data/processed/comparison_summary.csv`.*

![Phase-folded TESS light curves for BL Cam, CY Aqr, and SX Phe](../outputs/figures/fig6_comparison_stars.png)

`BL Cam` has the shortest pulsation period (`56.30 min`) and lowest semi-amplitude (`94.43 mmag`) among the three stars with analyzed TESS light curves. Its lower `CROWDSAP = 0.8562` compared with `SX Phe` (`0.9996`) and `CY Aqr` (`0.9984`) indicates non-negligible field crowding that warrants caution when comparing absolute amplitudes.

---

## 5. Discussion & Caveats

<!-- source: paper/limitations.md -->
Our measured dominant frequency (`f0 ≈ 25.576–25.579 d⁻¹`) agrees closely with prior spectroscopic and photometric studies [@alvarez2011_3070; @zong2019_2557; @szewczuk2026_9076], and its independent recovery in both space-based TESS and ground-based ZTF data reinforces its robustness. Key caveats remain:
1. **Single TESS sector:** A `24.94 d` baseline limits frequency resolution ($\sim 0.04\,\text{d}^{-1}$) and precludes independent orbital constraints.
2. **Incomplete comparison light curves:** TESS SPOC `lc.fits` products were not obtained for `DY Peg`, `XX Cyg`, or `AI Vel` in this run, and ZTF coverage for `BL Cam` is currently limited to `g`-band.
3. **Gaia DR3 completeness:** Complete (`6/6` targets), confirming `BL Cam`'s extreme metal deficiency (`[M/H] = -2.16`), distance (`679.13 ± 9.38 pc`), and elevated `RUWE = 1.551`.
4. **Pre-whitening verification:** Although step 6 (`50.82918 d⁻¹`) is now flagged as `comb_candidate(f1+f3)`, formal uncertainty estimates and secondary-mode confirmation (e.g., Monte Carlo / `PERIOD04`) remain pending.

---

## 6. Conclusion

We built a fully reproducible, audited pipeline for studying `BL Cam` alongside related SX Phe / δ Sct stars:
1. TESS Sector 19 and ZTF `g`-band photometry independently confirm `BL Cam`'s dominant pulsation at `f0 ≈ 25.576–25.577 d⁻¹` (`P0 ≈ 56.30 min`), with ZTF recovering a clean asymmetric light curve over `7.27` years.
2. Preliminary pre-whitening identifies `2f0`, `3f0`, two independent frequency candidates (`25.25019 d⁻¹`, `46.39112 d⁻¹`), and a combination candidate `comb_candidate(f1+f3)` (`50.82918 d⁻¹`).
3. Relative to `SX Phe` (`79.15 min`) and `CY Aqr` (`87.90 min`), `BL Cam` is the shortest-period pulsator analyzed, the most metal-poor in Gaia DR3 (`[M/H] = -2.16`), and shows elevated `RUWE = 1.551` consistent with possible multiplicity.
4. Follow-up work should incorporate additional TESS sectors, unify `HJD` and `BJD_TDB` across multi-band (`g,r`) ZTF and historical `O−C` records, and formally validate the residual pulsation spectrum.

---

## 7. References

<!-- source: literature/references.bib -->
The complete verified bibliography is maintained in `literature/references.bib` and `literature/sources.md`:

- **`szewczuk2026_9076`**: W. Szewczuk, J. Daszyńska-Daszkiewicz, P. Walczak, E. Rodríguez (2026), *Asteroseismology of the multiperiodic field SX Phe pulsator BL Camelopardalis*, arXiv:2608.19076, DOI: `10.1051/0004-6361/202660589`.
- **`alvarez2011_3070`**: M. Alvarez et al. (2011), *Spectroscopy of BL Cam - Observations*, arXiv:1103.3070, DOI: `10.48550/arXiv.1103.3070`.
- **`fauvaud2010_2748`**: S. Fauvaud et al. (2010), *The field high-amplitude SX Phe variable BL Cam: results from a multisite photometric campaign. II. Evidence of a binary - possibly triple - system*, arXiv:1004.2748.
- **`zong2019_2557`**: P. Zong et al. (2019), *Pulsations of the SX Phe Star BL Camelopardalis*, arXiv:1904.12557.
- **`abdelsabour2022_5080`**: M. Abdel-Sabour et al. (2022), *Photometric and Spectroscopic Analysis of the SX Phe Star BL Cam*, arXiv:2203.15080.
- **`lian2025_4189`**: M. Lian, J.-S. Niu, H.-F. Xue (2025), *CY Aquarii: A Triple System with Twin Companions*, arXiv:2504.14189, DOI: `10.3847/1538-4357/adc376`.
- **`niu2023_9477`**: J.-S. Niu, Y. Liu, H.-F. Xue (2023), *Uncorrelated Amplitude and Frequency Variations of the Harmonics in SX Phoenicis Star XX Cygni*, arXiv:2302.09477.
- **`walczak2026_4796`**: P. Walczak et al. (2026), *Asteroseismology of AI Velorum: a prototype of high-amplitude delta Scuti stars*, arXiv:2611.24796.
- **`ziaali2025_6780`**: E. Ziaali et al. (2025), *A complex network approach to TESS light curves of δ Sct stars*, arXiv:2509.06780.
- **`antoci2019_2018`**: V. Antoci et al. (2019), *The first view of δ Scuti and γ Doradus stars with the TESS mission*, arXiv:1909.12018.
- **`breger1998_2076`**: M. Breger, A. Pamyatnykh (1998), *Period Changes of Delta Scuti Stars and Stellar Evolution*, arXiv:astro-ph/9802076.
