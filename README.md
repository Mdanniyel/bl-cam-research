# BL Cam (SX Phoenicis) — Reproducible Research Repository

An auditable, reproducible undergraduate astronomy research repository studying the field SX Phoenicis pulsating variable star **BL Camelopardalis (`BL Cam`, `TIC 392774261`)** alongside comparison SX Phe / δ Scuti stars (`SX Phe`, `CY Aqr`, `DY Peg`, `XX Cyg`, `AI Vel`).

All numerical results, tables, and figures in [`paper/draft.md`](paper/draft.md) are generated programmatically from real downloaded observations recorded with SHA-256 checksums in [`data/raw/manifest.json`](data/raw/manifest.json).

## Status Summary

| Component | Status | Notes |
|---|---|---|
| Literature Harvesting (`literature/`) | Complete | 13 verified arXiv entries (`references.bib`, `sources.md`, raw Atom XML logs) |
| TESS Light Curves (`data/raw/tess/`) | Partial | `BL Cam` (S19), `SX Phe` (S2), `CY Aqr` (S42) SPOC 2-min cadence; gaps documented |
| ZTF Light Curve (`data/raw/ztf/`) | Partial | `BL Cam` ZTF `g`-band (`N=536`, `catflags=0`, `2,655.8 d`); `r`-band pending |
| Gaia DR3 Catalog (`data/raw/gaia/`) | Complete | 6/6 targets saved (`BL Cam` included: `[M/H]=-2.16`, `RUWE=1.551`) |
| Analysis Pipeline (`src/analyze_data.py`) | Complete | Produces `outputs/metrics.json`, processed CSVs, and 6 figures |
| Paper Template (`paper/template.md`) | Complete | Includes inline `<!-- source: ... -->` traceability tags |
| Limitations Audit (`paper/limitations.md`) | Complete | Explicitly audits missing sectors, cadence, crowding, and preliminary steps |
| Hebrew Draft (`paper/draft.md`) | Complete (Markdown) | Grounded strictly in `outputs/metrics.json` and `literature/references.bib` |
| English Draft (`paper/draft_en.md`) | Complete (Markdown) | Parallel English version matching `paper/draft.md` |

## Repository Layout

```text
.
├── README.md
├── data/
│   ├── raw/                  # Downloaded TESS FITS, ZTF CSV, Gaia/TIC CSVs + manifest.json
│   └── processed/            # Cleaned light curves, periodogram peaks, O-C, comparison tables
├── literature/
│   ├── references.bib        # Verified BibTeX bibliography
│   ├── sources.md            # Human-readable bibliographic index & checksums
│   ├── arxiv_query_log.json  # Structured query metadata
│   └── raw/                  # Raw arXiv Atom XML responses
├── src/
│   ├── fetch_literature.py   # Queries arXiv Atom API
│   ├── fetch_data.py         # Queries MAST/TIC, MAST/TESS, Gaia DR3 TAP, IRSA/ZTF
│   ├── analyze_data.py       # Cleaning, Lomb-Scargle, preliminary pre-whitening, O-C, plots
│   └── verify_repo.py        # Audits manifest SHA-256 checksums, citations, and figures
├── outputs/
│   ├── metrics.json          # Machine-readable summary metrics
│   └── figures/              # Generated PNG figures referenced by draft.md
└── paper/
    ├── template.md           # Structured paper template with traceability tags
    ├── draft.md              # Hebrew draft strictly grounded in processed outputs
    └── limitations.md        # Explicit audit of gaps, caveats, and open questions
```

## Setup & Reproduction

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install numpy scipy pandas matplotlib astropy requests astroquery

# 1. Harvest verified literature metadata (arXiv Atom API)
python src/fetch_literature.py

# 2. Download raw astronomical data (MAST/TESS, Gaia DR3 TAP, IRSA/ZTF)
python src/fetch_data.py

# 3. Run analysis pipeline & regenerate tables, metrics.json, and figures
python src/analyze_data.py

# 4. Verify repository integrity (SHA-256 checksums, citations, figure links)
python src/verify_repo.py
```

## Data Sources & Licensing

- **TESS (MAST):** Space-based photometry (`PDCSAP_FLUX`, 2-min SPOC cadence) via Mikulski Archive for Space Telescopes.
- **ZTF (IRSA):** Ground-based `g`-band photometry via NASA/IPAC Infrared Science Archive.
- **Gaia DR3 (ESA):** Astrometry and photometry via ESA Gaia TAP service.
- **Literature (arXiv):** Only bibliographic metadata, abstracts, DOIs/arXiv links, and raw Atom XML query logs are committed in order to respect publisher/arXiv redistribution norms. Full texts are linked directly from `literature/sources.md`.
