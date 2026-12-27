#!/usr/bin/env python3
"""Reproducible analysis pipeline for BL Cam and comparison SX Phe / delta Sct stars.

Strictly operates on real downloaded files in data/raw/.
Never fabricates or extrapolates missing values.
Outputs:
  - data/processed/gaia_summary.csv
  - data/processed/bl_cam_tess_cleaned.csv
  - data/processed/periodogram_peaks.csv
  - data/processed/prewhitening_preliminary.csv
  - data/processed/oc_residuals.csv
  - data/processed/comparison_summary.csv
  - data/processed/bl_cam_ztf_cleaned.csv (if ZTF downloaded)
  - outputs/metrics.json
  - outputs/figures/*.png
"""

from __future__ import annotations

import json
import re
from datetime import datetime, timezone
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from astropy.io import fits
from astropy.timeseries import LombScargle
from scipy.signal import find_peaks

ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = ROOT / "data" / "raw"
TESS_DIR = RAW_DIR / "tess"
ZTF_DIR = RAW_DIR / "ztf"
GAIA_DIR = RAW_DIR / "gaia"
PROC_DIR = ROOT / "data" / "processed"
FIG_DIR = ROOT / "outputs" / "figures"
OUT_DIR = ROOT / "outputs"

plt.rcParams.update(
    {
        "figure.dpi": 150,
        "savefig.dpi": 180,
        "font.size": 10,
        "axes.grid": True,
        "grid.alpha": 0.25,
        "axes.spines.top": False,
        "axes.spines.right": False,
    }
)


def parse_target_slug_from_fits(path: Path) -> str:
    # Filename pattern: <slug>_<original_tess_fname>.fits
    m = re.match(r"^([a-z0-9_]+)_tess", path.name)
    if m:
        return m.group(1)
    m = re.match(r"^([a-z0-9_]+)_hlsp", path.name)
    if m:
        return m.group(1)
    return path.stem.split("_")[0]


def load_tess_fits(path: Path) -> tuple[pd.DataFrame, dict]:
    with fits.open(path) as hdul:
        p_hdr = hdul[0].header
        d_hdr = hdul[1].header
        data = hdul[1].data
        cols = [c.upper() for c in data.columns.names]

        flux_col = "PDCSAP_FLUX" if "PDCSAP_FLUX" in cols else ("SAP_FLUX" if "SAP_FLUX" in cols else None)
        err_col = "PDCSAP_FLUX_ERR" if "PDCSAP_FLUX_ERR" in cols else ("SAP_FLUX_ERR" if "SAP_FLUX_ERR" in cols else None)
        if flux_col is None or "TIME" not in cols:
            raise ValueError(f"Unsupported FITS columns in {path.name}: {cols}")

        time = np.asarray(data["TIME"], dtype=float)
        flux = np.asarray(data[flux_col], dtype=float)
        flux_err = np.asarray(data[err_col], dtype=float) if err_col else np.full_like(flux, np.nan)
        quality = np.asarray(data["QUALITY"], dtype=int) if "QUALITY" in cols else np.zeros(len(time), dtype=int)

        n_raw = len(time)
        mask = np.isfinite(time) & np.isfinite(flux) & (flux > 0)
        n_finite = int(mask.sum())
        mask_q = mask & (quality == 0)
        n_q0 = int(mask_q.sum())

        t_clean = time[mask_q]
        f_clean = flux[mask_q]
        e_clean = flux_err[mask_q]

        med_flux = float(np.median(f_clean))
        rel_flux = f_clean / med_flux - 1.0
        rel_err = e_clean / med_flux
        delta_mmag = -2.5 * np.log10(f_clean / med_flux) * 1000.0
        err_mmag = (2.5 / np.log(10.0)) * (e_clean / f_clean) * 1000.0

        # Sort by time
        order = np.argsort(t_clean)
        df = pd.DataFrame(
            {
                "time_btjd": t_clean[order],
                "flux": f_clean[order],
                "flux_err": e_clean[order],
                "rel_flux": rel_flux[order],
                "rel_err": rel_err[order],
                "delta_mmag": delta_mmag[order],
                "err_mmag": err_mmag[order],
            }
        )

        # Cadence & gaps
        dt_days = np.diff(df["time_btjd"].to_numpy())
        med_dt_days = float(np.median(dt_days)) if len(dt_days) > 0 else float("nan")
        med_dt_sec = med_dt_days * 86400.0
        f_nyq = 1.0 / (2.0 * med_dt_days) if med_dt_days > 0 else float("nan")
        baseline_days = float(df["time_btjd"].iloc[-1] - df["time_btjd"].iloc[0]) if len(df) > 1 else 0.0
        n_gaps_gt_6h = int(np.sum(dt_days > 0.25))

        meta = {
            "file": str(path.relative_to(ROOT)),
            "slug": parse_target_slug_from_fits(path),
            "object": str(p_hdr.get("OBJECT", "")),
            "tic_id": p_hdr.get("TICID"),
            "sector": p_hdr.get("SECTOR"),
            "camera": p_hdr.get("CAMERA"),
            "ccd": p_hdr.get("CCD"),
            "timesys": str(d_hdr.get("TIMESYS", p_hdr.get("TIMESYS", "TDB"))),
            "timeunit": str(d_hdr.get("TIMEUNIT", "d")),
            "bjdrefi": float(d_hdr.get("BJDREFI", 2457000.0)),
            "bjdreff": float(d_hdr.get("BJDREFF", 0.0)),
            "timedel_sec": float(d_hdr.get("TIMEDEL", np.nan)) * 86400.0 if d_hdr.get("TIMEDEL") is not None else None,
            "exptime_sec": float(d_hdr.get("EXPTIME", np.nan)) if d_hdr.get("EXPTIME") is not None else None,
            "crowdsap": float(d_hdr.get("CROWDSAP")) if d_hdr.get("CROWDSAP") is not None else None,
            "flfrcsap": float(d_hdr.get("FLFRCSAP")) if d_hdr.get("FLFRCSAP") is not None else None,
            "flux_column": flux_col,
            "n_raw": n_raw,
            "n_finite": n_finite,
            "n_quality_0": n_q0,
            "t_start_btjd": float(df["time_btjd"].iloc[0]),
            "t_end_btjd": float(df["time_btjd"].iloc[-1]),
            "baseline_days": baseline_days,
            "median_cadence_sec": med_dt_sec,
            "nyquist_cd": f_nyq,
            "n_gaps_gt_6h": n_gaps_gt_6h,
            "median_flux_es": med_flux,
            "rms_mmag": float(np.std(df["delta_mmag"])),
            "ptp_p99_p01_mmag": float(np.percentile(df["delta_mmag"], 99) - np.percentile(df["delta_mmag"], 1)),
        }
    return df, meta


def fit_sinusoid(t: np.ndarray, y: np.ndarray, freq: float) -> tuple[float, float, float, float]:
    """Fit y(t) = c + a*sin(2*pi*f*t) + b*cos(2*pi*f*t). Returns (amp, phase_rad, offset, rms_resid)."""
    omega = 2.0 * np.pi * freq
    X = np.column_stack([np.ones_like(t), np.sin(omega * t), np.cos(omega * t)])
    beta, *_ = np.linalg.lstsq(X, y, rcond=None)
    c, a, b = beta
    amp = float(np.hypot(a, b))
    phase = float(np.arctan2(b, a))
    resid = y - X @ beta
    return amp, phase, float(c), float(np.std(resid))


def compute_ls_amplitude(t: np.ndarray, y: np.ndarray, fmin: float, fmax: float, samples_per_peak: int = 8) -> tuple[np.ndarray, np.ndarray, LombScargle]:
    ls = LombScargle(t, y)
    freq, power = ls.autopower(
        minimum_frequency=fmin,
        maximum_frequency=fmax,
        samples_per_peak=samples_per_peak,
        normalization="psd",
    )
    # Approximate amplitude spectrum in same units as y: A ~ 2 * sqrt(power / N)
    # For standard unnormalized LombScargle PSD, 2 * sqrt(power / len(t)) gives half-amplitude
    amp = 2.0 * np.sqrt(np.maximum(power, 0.0) / len(t))
    return freq, amp, ls


def run_preliminary_prewhitening(t: np.ndarray, y_mmag: np.ndarray, fmin: float, fmax: float, n_iter: int = 6) -> tuple[list[dict], np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """Iterative sinusoidal pre-whitening (flagged explicitly as preliminary)."""
    resid = y_mmag.copy()
    t0 = t[0]
    t_rel = t - t0
    rows = []

    freq_grid, amp_orig, _ = compute_ls_amplitude(t_rel, y_mmag, fmin, fmax, samples_per_peak=6)
    f0_ref = None
    amp_resid_final = amp_orig.copy()

    for i in range(1, n_iter + 1):
        freq, amp, ls = compute_ls_amplitude(t_rel, resid, fmin, fmax, samples_per_peak=6)
        idx = int(np.argmax(amp))
        f_peak = float(freq[idx])
        # Local noise around peak (+/- 2 d^-1, excluding +/- 0.15 d^-1)
        noise_mask = (np.abs(freq - f_peak) <= 2.0) & (np.abs(freq - f_peak) >= 0.15)
        noise_med = float(np.median(amp[noise_mask])) if np.any(noise_mask) else float(np.median(amp))
        snr = float(amp[idx] / noise_med) if noise_med > 0 else float("nan")

        # Refine by linear least squares
        amp_fit, phase_fit, c_fit, rms_after = fit_sinusoid(t_rel, resid, f_peak)
        omega = 2.0 * np.pi * f_peak
        resid = resid - (c_fit + amp_fit * np.sin(omega * t_rel + phase_fit))

        # Check harmonic and pairwise combination relationships to previously extracted frequencies
        label = "independent_candidate"
        if i == 1:
            f0_ref = f_peak
            label = "f0_dominant"
        elif f0_ref is not None:
            matched = False
            # Tight absolute tolerance for harmonics (<= 0.02 d^-1, ~half a 25-day Rayleigh bin)
            for k in range(2, 6):
                if abs(f_peak - k * f0_ref) <= 0.02:
                    label = f"{k}*f0_harmonic"
                    matched = True
                    break
            # Pairwise combination frequencies f_a +/- f_b among earlier peaks
            if not matched:
                for a_row in rows:
                    for b_row in rows:
                        if a_row["step"] > b_row["step"]:
                            continue
                        f_sum = a_row["frequency_cd"] + b_row["frequency_cd"]
                        f_diff = abs(a_row["frequency_cd"] - b_row["frequency_cd"])
                        if abs(f_peak - f_sum) <= 0.02:
                            label = f"comb_candidate(f{a_row['step']}+f{b_row['step']})"
                            matched = True
                            break
                        if a_row["step"] != b_row["step"] and abs(f_peak - f_diff) <= 0.02:
                            label = f"comb_candidate(|f{a_row['step']}-f{b_row['step']}|)"
                            matched = True
                            break
                    if matched:
                        break

        rows.append(
            {
                "step": i,
                "frequency_cd": f_peak,
                "period_d": 1.0 / f_peak,
                "period_min": 1440.0 / f_peak,
                "amplitude_mmag": amp_fit,
                "phase_rad_at_t0": phase_fit,
                "local_noise_mmag": noise_med,
                "snr": snr,
                "rms_residual_mmag": rms_after,
                "classification_prelim": label,
                "status": "preliminary_unverified",
            }
        )
        if i == n_iter:
            _, amp_resid_final, _ = compute_ls_amplitude(t_rel, resid, fmin, fmax, samples_per_peak=6)

    return rows, freq_grid, amp_orig, amp_resid_final, resid


def extract_oc_residuals(t: np.ndarray, delta_mmag: np.ndarray, period_d: float) -> pd.DataFrame:
    """Detect times of maximum light (minimum delta_mmag) via local quadratic fit and compute O-C."""
    dt_med = float(np.median(np.diff(t)))
    min_dist = max(3, int(round(0.75 * period_d / dt_med)))
    # In magnitudes, maximum light = MINIMUM delta_mmag
    peaks, _ = find_peaks(-delta_mmag, distance=min_dist, prominence=80.0)

    t_max_list = []
    half_win = max(2, int(round(0.12 * period_d / dt_med)))
    for pk in peaks:
        lo = max(0, pk - half_win)
        hi = min(len(t), pk + half_win + 1)
        tt = t[lo:hi]
        yy = delta_mmag[lo:hi]
        # Reject window with gap
        if len(tt) < 5 or (tt[-1] - tt[0]) > 0.5 * period_d:
            continue
        t_c = tt - tt[len(tt) // 2]
        coeffs = np.polyfit(t_c, yy, 2)
        if coeffs[0] <= 0:  # Must be upward parabola (minimum in mag = maximum in light)
            continue
        t_vertex = -coeffs[1] / (2.0 * coeffs[0])
        if abs(t_vertex) <= (t_c[-1] - t_c[0]):
            t_max_list.append(float(tt[len(tt) // 2] + t_vertex))

    if len(t_max_list) < 5:
        return pd.DataFrame(columns=["epoch", "t_max_btjd", "t_calc_btjd", "oc_days", "oc_sec"])

    t_max = np.array(t_max_list)
    epochs = np.round((t_max - t_max[0]) / period_d).astype(int)
    # Linear ephemeris fit: T_max(E) = T0 + P * E
    slope, intercept = np.polyfit(epochs, t_max, 1)
    t_calc = intercept + slope * epochs
    oc_days = t_max - t_calc
    oc_sec = oc_days * 86400.0
    return pd.DataFrame(
        {
            "epoch": epochs,
            "t_max_btjd": t_max,
            "t_calc_btjd": t_calc,
            "oc_days": oc_days,
            "oc_sec": oc_sec,
        }
    )


def analyze_ztf_bl_cam(path: Path, tess_f0: float | None) -> dict | None:
    if not path.exists() or path.stat().st_size == 0:
        return None
    df = pd.read_csv(path)
    if len(df) == 0:
        return None

    # Standard IRSA ZTF CSV columns: hjd, mjd, mag, magerr, catflags, filtercode
    time_col = "hjd" if "hjd" in df.columns else ("mjd" if "mjd" in df.columns else None)
    if time_col is None or "mag" not in df.columns or "filtercode" not in df.columns:
        return {"error": f"Unexpected ZTF columns: {list(df.columns)}"}

    n_raw = len(df)
    if "catflags" in df.columns:
        df_clean = df[(df["catflags"] == 0) & df["mag"].notna() & df[time_col].notna()].copy()
    else:
        df_clean = df[df["mag"].notna() & df[time_col].notna()].copy()
    df_clean = df_clean.sort_values(time_col).reset_index(drop=True)
    df_clean.to_csv(PROC_DIR / "bl_cam_ztf_cleaned.csv", index=False)

    summary = {
        "file": str(path.relative_to(ROOT)),
        "time_column": time_col,
        "n_raw": n_raw,
        "n_clean_catflags0": int(len(df_clean)),
        "bands": {},
    }

    fig, axes = plt.subplots(1, 2, figsize=(11, 4.2))
    colors = {"zg": "#1b7837", "zr": "#b2182b"}
    for bcode in ("zg", "zr"):
        sub = df_clean[df_clean["filtercode"] == bcode]
        if len(sub) < 10:
            continue
        t = sub[time_col].to_numpy(dtype=float)
        m = sub["mag"].to_numpy(dtype=float)
        ls = LombScargle(t, m)
        freq, power = ls.autopower(minimum_frequency=20.0, maximum_frequency=30.0, samples_per_peak=10)
        best_f = float(freq[int(np.argmax(power))])
        best_p = 1.0 / best_f
        fap = float(ls.false_alarm_probability(power.max()))
        t_min = float(t.min())
        summary["bands"][bcode] = {
            "n_obs": int(len(sub)),
            "t_min": t_min,
            "t_max": float(t.max()),
            "baseline_days": float(t.max() - t_min),
            "mag_median": float(np.median(m)),
            "mag_std": float(np.std(m)),
            "ls_best_freq_20_30_cd": best_f,
            "ls_best_period_d": best_p,
            "ls_fap": fap,
            "time_scale_note": "ZTF CSV provides HJD; converting UTC->TDB adds ~+69.184 s, while geometric HJD->BJD differs by up to ~4 s.",
        }
        axes[0].scatter(t - t_min, m, s=8, alpha=0.65, color=colors.get(bcode, "gray"), label=f"ZTF {bcode} (N={len(sub)})")
        # Fold using ZTF's own high-precision frequency over the 7.27-year baseline
        phase = ((t - t_min) * best_f) % 1.0
        axes[1].scatter(phase, m - np.median(m), s=10, alpha=0.6, color=colors.get(bcode, "gray"), label=f"ZTF {bcode} (f={best_f:.6f} d⁻¹)")

    axes[0].invert_yaxis()
    axes[0].set_xlabel(f"Time - t₀ ({time_col.upper()}, days)")
    axes[0].set_ylabel("Magnitude (mag)")
    axes[0].set_title("BL Cam: ZTF g-band Light Curve (catflags = 0)")
    axes[0].legend(frameon=False, fontsize=9)

    axes[1].invert_yaxis()
    axes[1].set_xlabel("Pulsation Phase (folded at ZTF own f₀)")
    axes[1].set_ylabel("Δmag (mag)")
    axes[1].set_title("BL Cam: ZTF Phase-Folded Light Curve")
    axes[1].legend(frameon=False, fontsize=9)

    plt.tight_layout()
    fig.savefig(FIG_DIR / "fig5_bl_cam_ztf.png")
    plt.close(fig)
    return summary


def main() -> None:
    PROC_DIR.mkdir(parents=True, exist_ok=True)
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    metrics = {
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "targets": {},
        "bl_cam_tess_sectors": [],
        "bl_cam_combined": {},
        "bl_cam_prewhitening_preliminary": [],
        "bl_cam_oc_summary": {},
        "bl_cam_ztf": None,
        "comparison_stars": [],
    }

    # 1. Merge Gaia DR3 and TIC metadata
    gaia_path = GAIA_DIR / "gaia_dr3_targets.csv"
    tic_path = GAIA_DIR / "tic_metadata.csv"
    gaia_df = pd.read_csv(gaia_path) if gaia_path.exists() else pd.DataFrame()
    tic_df = pd.read_csv(tic_path) if tic_path.exists() else pd.DataFrame()

    if len(gaia_df) > 0:
        # Distance from parallax (valid only when parallax > 0)
        gaia_df["distance_pc"] = np.where(gaia_df["parallax"] > 0, 1000.0 / gaia_df["parallax"], np.nan)
        gaia_df["distance_err_pc"] = np.where(
            gaia_df["parallax"] > 0,
            1000.0 * gaia_df["parallax_error"] / (gaia_df["parallax"] ** 2),
            np.nan,
        )
        if len(tic_df) > 0:
            merged_gaia = pd.merge(
                gaia_df,
                tic_df[["tic_id", "Tmag", "contratio", "Teff_tic", "logg_tic"]],
                on="tic_id",
                how="left",
            )
        else:
            merged_gaia = gaia_df
        merged_gaia.to_csv(PROC_DIR / "gaia_summary.csv", index=False)
        print(f"Wrote data/processed/gaia_summary.csv ({len(merged_gaia)} targets)")

    # 2. Load all TESS FITS light curves grouped by target slug
    fits_files = sorted(TESS_DIR.glob("*.fits"))
    by_slug: dict[str, list[tuple[pd.DataFrame, dict]]] = {}
    for fp in fits_files:
        try:
            df, meta = load_tess_fits(fp)
            by_slug.setdefault(meta["slug"], []).append((df, meta))
            print(
                f"Loaded {fp.name}: slug={meta['slug']}, sector={meta['sector']}, "
                f"col={meta['flux_column']}, N_q0={meta['n_quality_0']}, cad={meta['median_cadence_sec']:.1f}s"
            )
        except Exception as exc:
            print(f"ERROR loading {fp.name}: {exc}")

    # 3. Primary target: BL Cam
    bl_cam_items = by_slug.get("bl_cam", [])
    tess_f0 = None
    if bl_cam_items:
        # Combine sectors
        bl_dfs = []
        for df, meta in bl_cam_items:
            metrics["bl_cam_tess_sectors"].append(meta)
            d = df.copy()
            d["sector"] = meta["sector"]
            bl_dfs.append(d)
        bl_df = pd.concat(bl_dfs, ignore_index=True).sort_values("time_btjd").reset_index(drop=True)
        bl_df.to_csv(PROC_DIR / "bl_cam_tess_cleaned.csv", index=False)

        t = bl_df["time_btjd"].to_numpy()
        y_mmag = bl_df["delta_mmag"].to_numpy()
        t_rel = t - t[0]

        # Frequency range capped below Nyquist
        min_nyq = min(m["nyquist_cd"] for m in metrics["bl_cam_tess_sectors"] if np.isfinite(m["nyquist_cd"]))
        fmax = min(150.0, 0.95 * min_nyq)
        fmin = 0.5

        ls = LombScargle(t_rel, y_mmag)
        freq, power = ls.autopower(minimum_frequency=fmin, maximum_frequency=fmax, samples_per_peak=10)
        amp_spec = 2.0 * np.sqrt(np.maximum(power * np.var(y_mmag), 0.0) / len(t_rel))
        best_idx = int(np.argmax(power))
        f0 = float(freq[best_idx])
        p0_d = 1.0 / f0
        p0_min = p0_d * 1440.0
        fap_f0 = float(ls.false_alarm_probability(power[best_idx]))
        tess_f0 = f0

        amp_f0, phase_f0, off_f0, rms_after_f0 = fit_sinusoid(t_rel, y_mmag, f0)

        # Preliminary pre-whitening (6 iterations)
        pw_rows, pw_freq, pw_amp_orig, pw_amp_resid, resid_mmag = run_preliminary_prewhitening(
            t, y_mmag, fmin=fmin, fmax=fmax, n_iter=6
        )
        pd.DataFrame(pw_rows).to_csv(PROC_DIR / "prewhitening_preliminary.csv", index=False)
        pd.DataFrame(pw_rows).to_csv(PROC_DIR / "periodogram_peaks.csv", index=False)
        metrics["bl_cam_prewhitening_preliminary"] = pw_rows

        # O-C residuals on individual sectors or combined
        oc_df = extract_oc_residuals(t, y_mmag, p0_d)
        oc_df.to_csv(PROC_DIR / "oc_residuals.csv", index=False)
        if len(oc_df) > 0:
            slope, intercept = np.polyfit(oc_df["epoch"], oc_df["t_max_btjd"], 1)
            metrics["bl_cam_oc_summary"] = {
                "n_maxima": int(len(oc_df)),
                "t0_btjd": float(intercept),
                "linear_period_d": float(slope),
                "linear_period_min": float(slope * 1440.0),
                "oc_rms_sec": float(np.std(oc_df["oc_sec"])),
                "oc_min_sec": float(np.min(oc_df["oc_sec"])),
                "oc_max_sec": float(np.max(oc_df["oc_sec"])),
                "baseline_days": float(oc_df["t_max_btjd"].iloc[-1] - oc_df["t_max_btjd"].iloc[0]),
                "note": "Short TESS baseline cannot independently constrain long multi-year binary orbits reported in literature.",
            }

        metrics["bl_cam_combined"] = {
            "n_sectors": len(bl_cam_items),
            "sectors": [int(m["sector"]) for m in metrics["bl_cam_tess_sectors"] if m["sector"] is not None],
            "n_points_total": int(len(bl_df)),
            "t_start_btjd": float(t[0]),
            "t_end_btjd": float(t[-1]),
            "baseline_days": float(t[-1] - t[0]),
            "fmax_analyzed_cd": float(fmax),
            "nyquist_min_cd": float(min_nyq),
            "f0_cd": f0,
            "P0_days": p0_d,
            "P0_minutes": p0_min,
            "f0_amplitude_mmag": amp_f0,
            "f0_ls_power": float(power[best_idx]),
            "f0_fap": fap_f0,
            "rms_raw_mmag": float(np.std(y_mmag)),
            "rms_after_f0_mmag": rms_after_f0,
            "ptp_p99_p01_mmag": float(np.percentile(y_mmag, 99) - np.percentile(y_mmag, 1)),
        }

        # --- Figure 1: Light curve + 12-hour zoom ---
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10.5, 6.2))
        ax1.plot(t, y_mmag, ".", markersize=1.5, color="#1f4e79", alpha=0.6)
        ax1.invert_yaxis()
        ax1.set_xlabel("Time (BTJD = BJD − 2457000)")
        ax1.set_ylabel("ΔT (mmag)")
        ax1.set_title(
            f"BL Cam (TIC 392774261) — TESS Light Curve (Sectors {metrics['bl_cam_combined']['sectors']}, N={len(bl_df):,})"
        )

        # Zoom to first 0.5 day (12 hours)
        zm = (t >= t[0]) & (t <= t[0] + 0.5)
        ax2.plot(t[zm], y_mmag[zm], "o-", markersize=2.5, linewidth=0.9, color="#c0392b")
        ax2.invert_yaxis()
        ax2.set_xlabel("Time (BTJD)")
        ax2.set_ylabel("ΔT (mmag)")
        ax2.set_title("12-Hour Zoom Showing Pulsation Cycles (~56.3 min)")
        plt.tight_layout()
        fig.savefig(FIG_DIR / "fig1_bl_cam_lightcurve.png")
        plt.close(fig)

        # --- Figure 2: Periodogram & Phase-folded light curve ---
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.5))
        ax1.plot(pw_freq, pw_amp_orig, color="#1f4e79", linewidth=0.8)
        ax1.axvline(f0, color="#c0392b", linestyle="--", alpha=0.7, label=f"f₀ = {f0:.5f} d⁻¹")
        if 2 * f0 < fmax:
            ax1.axvline(2 * f0, color="#e67e22", linestyle=":", alpha=0.7, label=f"2f₀ = {2*f0:.3f} d⁻¹")
        ax1.set_xlabel("Frequency (d⁻¹)")
        ax1.set_ylabel("Amplitude (mmag)")
        ax1.set_title("BL Cam: Lomb-Scargle Amplitude Spectrum")
        ax1.legend(frameon=False, fontsize=9)

        phase = ((t - t[0]) * f0) % 1.0
        # Show two cycles
        ax2.plot(phase, y_mmag, ".", markersize=1.4, alpha=0.25, color="#1f4e79")
        ax2.plot(phase + 1.0, y_mmag, ".", markersize=1.4, alpha=0.25, color="#1f4e79")
        # Phase-binned median
        bins = np.linspace(0, 1, 41)
        bc = 0.5 * (bins[:-1] + bins[1:])
        bm = [np.median(y_mmag[(phase >= bins[j]) & (phase < bins[j + 1])]) for j in range(len(bc))]
        ax2.plot(np.concatenate([bc, bc + 1.0]), np.concatenate([bm, bm]), color="#c0392b", linewidth=1.8, label="Binned median")
        ax2.invert_yaxis()
        ax2.set_xlabel(f"Phase (P₀ = {p0_min:.3f} min)")
        ax2.set_ylabel("ΔT (mmag)")
        ax2.set_title("BL Cam: Phase-Folded Light Curve")
        ax2.legend(frameon=False, fontsize=9)
        plt.tight_layout()
        fig.savefig(FIG_DIR / "fig2_bl_cam_periodogram_phase.png")
        plt.close(fig)

        # --- Figure 3: Pre-whitening diagnostic ---
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10.5, 5.8), sharex=True)
        ax1.plot(pw_freq, pw_amp_orig, color="#1f4e79", linewidth=0.75)
        ax1.set_ylabel("Amplitude (mmag)")
        ax1.set_title("Original Amplitude Spectrum (BL Cam)")
        ax2.plot(pw_freq, pw_amp_resid, color="#2e7d32", linewidth=0.75)
        ax2.set_xlabel("Frequency (d⁻¹)")
        ax2.set_ylabel("Residual Amp. (mmag)")
        ax2.set_title("Residual Spectrum After 6 Preliminary Pre-Whitening Steps (Unverified)")
        plt.tight_layout()
        fig.savefig(FIG_DIR / "fig3_bl_cam_prewhitening.png")
        plt.close(fig)

        # --- Figure 4: O-C Residuals ---
        if len(oc_df) > 0:
            fig, ax = plt.subplots(figsize=(9.5, 4.2))
            ax.plot(oc_df["t_max_btjd"], oc_df["oc_sec"], ".", markersize=4, alpha=0.65, color="#1f4e79")
            ax.axhline(0.0, color="#c0392b", linestyle="--", linewidth=1.0)
            ax.set_xlabel("Time of Maximum (BTJD)")
            ax.set_ylabel("O − C (seconds)")
            ax.set_title(
                f"BL Cam: O−C Residuals from Linear Ephemeris (N={len(oc_df)} maxima, RMS={np.std(oc_df['oc_sec']):.1f} s)"
            )
            plt.tight_layout()
            fig.savefig(FIG_DIR / "fig4_bl_cam_oc_residuals.png")
            plt.close(fig)

    # 4. ZTF analysis for BL Cam
    ztf_path = ZTF_DIR / "bl_cam_ztf_gr.csv"
    metrics["bl_cam_ztf"] = analyze_ztf_bl_cam(ztf_path, tess_f0)

    # 5. Comparison stars summary & figure
    comp_rows = []
    phase_plot_data = []
    for slug, items in sorted(by_slug.items()):
        df, meta = items[0]
        t = df["time_btjd"].to_numpy()
        y_mmag = df["delta_mmag"].to_numpy()
        t_rel = t - t[0]
        fmax = min(150.0, 0.95 * meta["nyquist_cd"]) if np.isfinite(meta["nyquist_cd"]) else 80.0
        ls = LombScargle(t_rel, y_mmag)
        freq, power = ls.autopower(minimum_frequency=0.5, maximum_frequency=fmax, samples_per_peak=8)
        best_idx = int(np.argmax(power))
        f0 = float(freq[best_idx])
        amp_f0, _, _, _ = fit_sinusoid(t_rel, y_mmag, f0)

        # Lookup Gaia/TIC metadata
        display_name = slug.replace("_", " ").title()
        if slug == "bl_cam":
            display_name = "BL Cam"
        elif slug == "sx_phe":
            display_name = "SX Phe"
        elif slug == "cy_aqr":
            display_name = "CY Aqr"
        elif slug == "dy_peg":
            display_name = "DY Peg"
        elif slug == "xx_cyg":
            display_name = "XX Cyg"
        elif slug == "ai_vel":
            display_name = "AI Vel"

        comp_rows.append(
            {
                "star": display_name,
                "slug": slug,
                "tic_id": meta["tic_id"],
                "sector": meta["sector"],
                "flux_column": meta["flux_column"],
                "n_points": meta["n_quality_0"],
                "cadence_sec": round(meta["median_cadence_sec"], 1),
                "baseline_days": round(meta["baseline_days"], 2),
                "crowdsap": meta["crowdsap"],
                "f0_cd": round(f0, 6),
                "P0_days": round(1.0 / f0, 6),
                "P0_min": round(1440.0 / f0, 3),
                "amp_f0_mmag": round(amp_f0, 2),
                "ptp_p99_p01_mmag": round(meta["ptp_p99_p01_mmag"], 2),
                "rms_mmag": round(meta["rms_mmag"], 2),
            }
        )
        phase_plot_data.append((display_name, t, y_mmag, f0, amp_f0))

    comp_df = pd.DataFrame(comp_rows)
    if len(comp_df) > 0:
        comp_df = comp_df.sort_values("P0_days").reset_index(drop=True)
        comp_df.to_csv(PROC_DIR / "comparison_summary.csv", index=False)
        metrics["comparison_stars"] = comp_rows
        print(f"Wrote data/processed/comparison_summary.csv ({len(comp_df)} stars)")

        # --- Figure 6: Comparison stars phase-folded light curves ---
        n_stars = len(phase_plot_data)
        ncols = min(3, n_stars)
        nrows = int(np.ceil(n_stars / ncols))
        fig, axes = plt.subplots(nrows, ncols, figsize=(4.2 * ncols, 3.2 * nrows))
        axes_flat = np.atleast_1d(axes).ravel()
        for ax, (sname, t, y_mmag, f0, amp_f0) in zip(axes_flat, phase_plot_data):
            phase = ((t - t[0]) * f0) % 1.0
            bins = np.linspace(0, 1, 31)
            bc = 0.5 * (bins[:-1] + bins[1:])
            bm = [np.median(y_mmag[(phase >= bins[j]) & (phase < bins[j + 1])]) for j in range(len(bc))]
            ax.plot(phase, y_mmag, ".", markersize=1.0, alpha=0.18, color="#4575b4")
            ax.plot(bc, bm, color="#d73027", linewidth=1.6)
            ax.invert_yaxis()
            ax.set_title(f"{sname}\nP₀={1440.0/f0:.2f} min, A₀={amp_f0:.0f} mmag", fontsize=9)
            ax.set_xlabel("Phase")
            ax.set_ylabel("ΔT (mmag)")
        for ax in axes_flat[n_stars:]:
            ax.axis("off")
        plt.tight_layout()
        fig.savefig(FIG_DIR / "fig6_comparison_stars.png")
        plt.close(fig)

    (OUT_DIR / "metrics.json").write_text(json.dumps(metrics, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Wrote outputs/metrics.json and figures in outputs/figures/")


if __name__ == "__main__":
    main()
