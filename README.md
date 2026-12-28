# Photometry, Asteroseismology, and Distance Determination of the Metal-Poor SX Phoenicis Variable BL Camelopardalis

## Overview

This public repository contains the analysis scripts, archival datasets, processed tables, bibliography, figures, and paper drafts for our undergraduate astrophysics study of the metal-poor SX Phoenicis pulsating variable star BL Camelopardalis (`BL Cam`, `TIC 392774261`) alongside comparison SX Phe / $\delta$ Scuti stars (`SX Phe`, `CY Aqr`, `DY Peg`, `XX Cyg`, `AI Vel`). The study combines dedicated ground-based CCD photometry from the Tel Aviv University (TAU) 8-inch rooftop telescope with TESS Sector 19 space photometry, Zwicky Transient Facility (ZTF) $g$-band monitoring, Gaia DR3 astrometry, and external Galactic dust maps. The Python pipeline handles data retrieval, quality filtering, differential aperture photometry, Lomb–Scargle periodograms, multi-harmonic Fourier model selection, rescaled $\chi^2(\omega)$ scans, simultaneous pre-whitening, $O - C$ timing analysis, and Period–Luminosity distance calculations. Running these scripts reproduces every processed CSV table, summary JSON file, and PNG figure used in [`paper/draft_en.md`](paper/draft_en.md).

## File Descriptions

### Analysis and Reproduction Scripts (`src/`)

- **`src/fetch_literature.py`**
  - **Description:** Queries the public arXiv Atom API for target and comparison-star papers and stores bibliographic metadata and query logs.
  - **Inputs:** Built-in arXiv ID list and search queries (network access required).
  - **Outputs:** `literature/raw/*.xml`, `literature/arxiv_query_log.json`, and bibliographic metadata used in `literature/sources.md` and `literature/references.bib`.
- **`src/fetch_data.py`**
  - **Description:** Downloads archival astronomical observations and catalog tables for BL Cam and the five comparison stars and logs SHA-256 checksums for every raw file.
  - **Inputs:** Remote queries to MAST/TESS, MAST/TIC v8, ESA Gaia DR3 TAP, and NASA/IPAC IRSA (ZTF).
  - **Outputs:** `data/raw/tess/*.fits`, `data/raw/tess/*_available_products.csv`, `data/raw/ztf/bl_cam_ztf_gr.csv`, `data/raw/gaia/gaia_dr3_targets.csv`, `data/raw/gaia/tic_metadata.csv`, and `data/raw/manifest.json`.
- **`src/analyze_tau_8in.py`**
  - **Description:** Performs constant-radius circular aperture photometry, differential comparison-star calibration (`C1`–`C3`), Lomb–Scargle analysis, Fourier model selection ($K = 1\text{--}4$), and maximum-light timing on the 2016 November 23 TAU 8-inch CCD frames.
  - **Inputs:** Pre-processed FITS frames in `data/raw/tau_8in/BLCam-*.fits` (not committed to Git due to size; ignored in `.gitignore`).
  - **Outputs:** `data/processed/bl_cam_tau_8in_photometry.csv`, `data/processed/tau_8in_sample_table.csv`, `outputs/tau_8in_metrics.json`, `outputs/figures/fig8_tau_8in_photometry.png`, and `outputs/figures/fig9_tau_8in_period_phase.png`.
- **`src/analyze_data.py`**
  - **Description:** Cleans TESS and ZTF light curves, computes Lomb–Scargle spectra, fits multi-harmonic Fourier models and rescaled $\chi^2(\omega)$ scans, runs simultaneous 10-mode pre-whitening, extracts $O - C$ timing residuals and the $3.11\;\mathrm{d}$ beat wave, evaluates P–L distances versus Gaia DR3, and computes stellar parameters.
  - **Inputs:** `data/raw/tess/*.fits`, `data/raw/ztf/bl_cam_ztf_gr.csv`, and `data/raw/gaia/gaia_dr3_targets.csv`.
  - **Outputs:** `data/processed/bl_cam_tess_cleaned.csv`, `data/processed/bl_cam_sample_table.csv`, `data/processed/bl_cam_ztf_cleaned.csv`, `data/processed/gaia_summary.csv`, `data/processed/fourier_model_selection.csv`, `data/processed/prewhitening.csv`, `data/processed/prewhitening_preliminary.csv`, `data/processed/periodogram_peaks.csv`, `data/processed/oc_residuals.csv`, `data/processed/comparison_summary.csv`, `outputs/metrics.json`, and `outputs/figures/fig1_*.png` through `fig7_*.png`.
- **`src/verify_repo.py`**
  - **Description:** Audits repository integrity by checking required paths, verifying SHA-256 checksums against `data/raw/manifest.json`, validating BibTeX citation keys, and checking embedded figure paths in both Markdown drafts.
  - **Inputs:** `data/raw/manifest.json`, `literature/references.bib`, `paper/draft.md`, `paper/draft_en.md`, and `outputs/figures/*.png`.
  - **Outputs:** Console verification report (exit code `0` on pass, `1` on error).

### Raw and Processed Data (`data/`)

- **`data/raw/manifest.json`:** SHA-256 checksums, download timestamps, and warning logs for all archived raw files.
- **`data/raw/tess/`:** SPOC 2-minute light-curve FITS files for BL Cam (Sector 19), SX Phe (Sector 2), and CY Aqr (Sector 42), plus MAST product availability CSVs.
- **`data/raw/ztf/bl_cam_ztf_gr.csv`:** Raw IRSA/ZTF $g$-band light curve of BL Cam (`N = 537` rows).
- **`data/raw/gaia/`:** Gaia DR3 astrometry/photometry (`gaia_dr3_targets.csv`) and TIC v8 metadata (`tic_metadata.csv`) for all six stars.
- **`data/processed/`:** Cleaned light curves, sample tables, Fourier model selection, pre-whitening tables, $O - C$ residuals, Gaia summary, and comparison-star summary CSVs generated by `src/analyze_data.py` and `src/analyze_tau_8in.py`.

### Outputs (`outputs/`)

- **`outputs/metrics.json`:** Machine-readable summary metrics from `src/analyze_data.py` (TESS, ZTF, pre-whitening, $O - C$, P–L, physical parameters, and comparison stars).
- **`outputs/tau_8in_metrics.json`:** Machine-readable summary metrics from `src/analyze_tau_8in.py`.
- **`outputs/figures/`:** Generated PNG figures (`fig1_bl_cam_lightcurve.png`, `fig2_bl_cam_periodogram_phase.png`, `fig3_bl_cam_fourier_chi2.png`, `fig4_bl_cam_prewhitening.png`, `fig5_bl_cam_ztf.png`, `fig6_bl_cam_oc_residuals.png`, `fig7_comparison_stars.png`, `fig8_tau_8in_photometry.png`, `fig9_tau_8in_period_phase.png`, plus earlier legacy versions `fig3_bl_cam_prewhitening.png`, `fig4_bl_cam_oc_residuals.png`, `fig6_comparison_stars.png`).

### Literature (`literature/`)

- **`literature/references.bib`:** Verified BibTeX bibliography (35 entries from arXiv, Crossref, and ADS).
- **`literature/sources.md`:** Human-readable bibliographic index and links.
- **`literature/arxiv_query_log.json` & `literature/raw/*.xml`:** Reproducible query logs and raw Atom XML responses from arXiv.

### Paper Drafts and Documentation (`paper/`, `docs/`)

- **`paper/draft_en.md`:** Active English Markdown draft incorporating the writing guide structure and review revisions (currently being iterated prior to updating LaTeX).
- **`paper/draft.md`:** Earlier Hebrew Markdown draft grounded in the initial TESS/ZTF/Gaia run.
- **`paper/main.tex` & `paper/BL_Cam_Yali_Beck.pdf`:** Previous LaTeX manuscript and compiled PDF (pending update once `paper/draft_en.md` is finalized).
- **`paper/template.md`:** Structured paper template with inline source-traceability comments.
- **`paper/limitations.md`:** Audit of missing sectors, cadence, crowding, and open follow-up items.
- **`docs/Lab_Paper_Writing_Guide.pdf`:** Tel Aviv University lab paper writing and submission guide.
- **`docs/paper_review_he.md`:** Detailed Hebrew peer-review audit of `paper/draft_en.md`.
- **`docs/assignment_guidelines.md` & `docs/defense_prep_he.md`:** Course preparation notes and oral-defense Q&A sheet.

## Setup and Reproduction

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install numpy scipy pandas matplotlib astropy requests astroquery

# 1. Harvest literature metadata (arXiv Atom API)
python src/fetch_literature.py

# 2. Download raw archival data (MAST/TESS, Gaia DR3 TAP, IRSA/ZTF)
python src/fetch_data.py

# 3. Run main analysis pipeline (regenerates CSVs, metrics.json, fig1–fig7)
python src/analyze_data.py

# 4. Run TAU 8-inch pipeline (requires local FITS frames in data/raw/tau_8in/)
python src/analyze_tau_8in.py

# 5. Verify repository integrity (SHA-256 checksums, citations, figure paths)
python src/verify_repo.py
```

## Data Sources and Licensing

- **TESS (MAST):** Space-based photometry (`PDCSAP_FLUX`, 2-min SPOC cadence) via Mikulski Archive for Space Telescopes.
- **ZTF (IRSA):** Ground-based $g$-band photometry via NASA/IPAC Infrared Science Archive.
- **Gaia DR3 (ESA):** Astrometry and photometry via ESA Gaia TAP service.
- **Dust Maps:** Bayestar2019 (Green et al. 2019) and Schlafly & Finkbeiner (2011) via IRSA Dust Service.
- **Literature (arXiv):** Only bibliographic metadata, abstracts, DOIs/arXiv links, and raw Atom XML query logs are committed in order to respect publisher/arXiv redistribution norms.
