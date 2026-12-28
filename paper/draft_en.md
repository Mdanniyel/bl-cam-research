# Multi-Survey Photometry, Asteroseismology, and Distance Determination of the Extremely Metal-Poor SX Phoenicis Star BL Camelopardalis

**Yali Beck**  
School of Physics and Astronomy, Tel Aviv University  
December 2026

---

## Abstract

We analyze four datasets—dedicated ground-based CCD photometry from the Tel Aviv University (TAU) 8-inch rooftop telescope (2016 November 23, clear `c1` filter, 161 clean frames, 2.25 hr), TESS Sector 19 space-based photometry (2-min cadence, 24.94 d, 16,730 clean epochs), Zwicky Transient Facility $g$-band data (7.27 yr, 536 epochs), and Gaia DR3 astrometry—to determine the pulsation spectrum, distance, and physical parameters of the extremely metal-poor SX Phoenicis star BL Camelopardalis ($[\mathrm{M/H}] = -2.16\;\mathrm{dex}$). From TESS, a Lomb–Scargle periodogram and fourth-order nonlinear Fourier fit ($K = 4$) give $f_0 = 25.5775 \pm 0.00002\;\mathrm{d}^{-1}$ ($P_0 = 56.300\;\mathrm{min}$) and $A_1 = 94.9 \pm 0.1\;\mathrm{mmag}$, with symmetric $\Delta\chi^2 = +1$ uncertainties verified around a rescaled $\chi^2(\omega)$ scan. Simultaneous 10-mode pre-whitening recovers the radial fundamental mode, its harmonics, a close non-radial mode at $f_3 = 25.253\;\mathrm{d}^{-1}$ ($f_3/f_1 = 0.9873$), and the combination $f_1 + f_3$. Timing of 597 TESS maxima reveals a $3.11 \pm 0.02\;\mathrm{d}$ beat wave ($A = 34.7 \pm 2.5\;\mathrm{s}$) matching $1/(f_1 - f_3) = 3.08\;\mathrm{d}$. The TAU 8-inch run spans 2.4 cycles three years earlier and independently recovers $P_0 = 55.98 \pm 0.28\;\mathrm{min}$ with $A_1 = 140.3\;\mathrm{mmag}$ in clear `c1`, sitting between ZTF $g$ ($f_{0,\mathrm{ZTF}} = 25.5768\;\mathrm{d}^{-1}$, $A_{g,1} = 166.6\;\mathrm{mmag}$) and TESS $T$ ($94.9\;\mathrm{mmag}$). ZTF residuals also show sidebands at $f_0 \pm 0.0069\;\mathrm{d}^{-1}$ consistent with the known $144\;\mathrm{d}$ binary orbit. Applying empirical extinction ($A_V = 0.74 \pm 0.10\;\mathrm{mag}$) relative to SX Phe resolves a $+4.04\sigma$ discrepancy, bringing Period–Luminosity distances of $710 \pm 65\;\mathrm{pc}$ (Cohen & Sarajedini 2012) and $653 \pm 55\;\mathrm{pc}$ (McNamara 2011) within $0.5\sigma$ of Gaia DR3 ($679 \pm 9\;\mathrm{pc}$). We derive $L = 4.3 \pm 0.7\;L_\odot$, $R = 1.25 \pm 0.10\;R_\odot$, $\bar{\rho} = 0.69 \pm 0.06\;\bar{\rho}_\odot$, and $M_\star \approx 0.9\text{--}1.4\;M_\odot$.

---

## 1. Introduction

Measuring the distance to a star without relying on direct geometry requires a way to infer its intrinsic luminosity $L$ from observable properties. Once $L$ and the observed bolometric flux $F$ are known, the inverse-square law relates them to the distance $d$ through

$$F = \frac{L}{4\pi d^2} \quad \Longrightarrow \quad d = \sqrt{\frac{L}{4\pi F}}.$$

In turn, a star's intrinsic luminosity depends on its radius $R$ and effective surface temperature $T_{\mathrm{eff}}$ via the Stefan–Boltzmann law,

$$L = 4\pi R^2 \sigma T_{\mathrm{eff}}^4,$$

where $\sigma$ is the Stefan–Boltzmann constant. In pulsating variable stars, internal pressure waves driven by opacity variations in the ionized helium zone cause both $R$ and $T_{\mathrm{eff}}$ to oscillate periodically. The resulting light curve encodes two complementary pieces of information: the shape and spectrum of its brightness variations probe the stellar interior, while the fundamental pulsation period $P$ tracks the star's bulk structure.

To first order, radial oscillations obey the period–mean density relation,

$$P \propto \frac{1}{\sqrt{G\bar{\rho}}},$$

or equivalently $P\sqrt{\bar{\rho}/\bar{\rho}_\odot} = Q$, where $G$ is the gravitational constant, $\bar{\rho}$ is the mean stellar density, and $Q$ is the pulsation constant for a given mode and stellar structure. Physically, a denser star experiences a stronger gravitational restoring force and completes each pulsation cycle more rapidly. Combined with the narrow temperature range of the classical instability strip, this scaling implies that more luminous, lower-density stars pulsate with longer periods—the physical basis of the Period–Luminosity (P–L) relation.

In logarithmic magnitude units, the P–L relation in a photometric band (here Johnson $V$) takes the linear form

$$M_V = a \log_{10}(P\;\mathrm{[d]}) + b,$$

where $M_V$ is the absolute magnitude (the apparent magnitude a star would have at a distance of $10\;\mathrm{pc}$), and the slope $a$ and zero point $b$ are calibrated empirically against pulsators of similar class, metallicity, and pulsation mode whose distances are anchored by trigonometric parallax, $d_p\;\mathrm{[pc]} = 1 / p\;\mathrm{[arcsec]}$. For any calibrated star observed at apparent magnitude $m_V$, the distance follows after accounting for wavelength-dependent interstellar extinction $A_V$:

$$d = 10^{(m_V - M_V - A_V + 5)/5}\;\mathrm{[pc]}.$$

Neglecting $A_V$ leaves the star appearing artificially faint and systematically overestimates $d$, an effect that grows severe near the Galactic plane.

Short-period pulsating variables occupy the lower classical instability strip, just above the main sequence near spectral types A and F. Population I stars in this region are classified as $\delta$ Scuti ($\delta$ Sct) variables, while their old, metal-poor Population II counterparts are known as SX Phoenicis (SX Phe) stars [@fauvaud2010_2748; @breger1998_2076]. High-amplitude SX Phe stars typically oscillate primarily in one or two radial modes with steep, asymmetric light curves, making them practical distance indicators for globular clusters, dwarf galaxies, and halo fields [@mcnamara2011; @cohen2012].

BL Camelopardalis (BL Cam, also cataloged as GD 428 and TIC 392774261) stands out within this class. Discovered to be variable in 1976 by Berg and Duthie (1977; see Alvarez et al. [@alvarez2011_3070]), it is the most metal-poor SX Phe star known in the Galactic field [@szewczuk2026_9076] and pulsates with an unusually short fundamental period of $56.3\;\mathrm{min}$ and a visual peak-to-peak amplitude of $300\text{--}350\;\mathrm{mmag}$ [@alvarez2011_3070]. Early multisite photometry revealed that, unlike simple monoperiodic SX Phe pulsators, BL Cam excites a dense spectrum of secondary modes alongside its dominant radial oscillation [@fauvaud2010_2748; @breger2008_5644; @breger2008_0856]. Long-term Observed-minus-Calculated ($O-C$) timing studies further complicated the picture: Fauvaud et al. [@fauvaud2010_2748] reported a secular period increase of $(1/P)\,dP/dt = (161 \pm 3)\times 10^{-9}\;\mathrm{yr}^{-1}$, a $144.2\;\mathrm{d}$ light-travel-time modulation consistent with a $0.46\text{--}1.0\;M_\odot$ companion at $\sim 0.7\;\mathrm{AU}$, and a tentative $\sim 3400\;\mathrm{d}$ modulation suggestive of a third, substellar body. Later ground-based campaigns painted a partially contrasting picture: Zong et al. [@zong2019_2557] detected a non-radial mode near $25.247 \pm 0.002\;\mathrm{d}^{-1}$ alongside a decreasing period rate $(1/P)\,dP/dt = -(2.39 \pm 0.08)\times 10^{-8}\;\mathrm{yr}^{-1}$ and a $14.01\;\mathrm{yr}$ $O-C$ cycle with no triple-system signature, while Abdel-Sabour et al. [@abdelsabour2022_5080] similarly found a decreasing period from 55 new maxima obtained at Kottamia Observatory. Most recently, Szewczuk et al. [@szewczuk2026_9076] combined TESS and Zwicky Transient Facility (ZTF) photometry with Bayesian seismic modeling, identifying the dominant radial fundamental mode, a dipole non-radial mode, and confirming a binary orbital period of $144\;\mathrm{d}$.

Placing BL Cam in context requires comparison with better-studied field pulsators in the same region of the Hertzsprung–Russell (H–R) diagram. Studies of TESS $\delta$ Sct light curves—including network-based morphological classifications [@ziaali2025_6780] and early Sectors 1–2 observations covering SX Phe itself [@antoci2019_2018]—provide a useful baseline. SX Phe is a bright, nearby, unreddened prototype exhibiting strong double-mode beating. CY Aquarii (CY Aqr) is a classic high-amplitude SX Phe variable whose 90-year timing record indicates a triple system with twin companions [@lian2025_4189]. DY Peg, XX Cyg—whose TESS periodogram displays its fundamental mode and 19 harmonics [@niu2023_9477]—and the multimode high-amplitude $\delta$ Sct prototype AI Vel [@walczak2026_4796] span slightly higher metallicities and luminosities across the lower instability strip.

Despite decades of ground-based monitoring, single-site campaigns on BL Cam suffer from diurnal aliasing at $\pm 1\;\mathrm{d}^{-1}$ and weather gaps that blend closely spaced frequencies, while purely optical analyses often neglect how strongly low-latitude Galactic extinction biases P–L distances. Here we combine continuous 2-minute TESS Sector 19 photometry with dedicated differential CCD photometry from the Tel Aviv University (TAU) 8-inch rooftop telescope (obtained 2016 November 23, $3.0\;\mathrm{yr}$ prior to TESS Sector 19), a 7.27-year ZTF $g$-band light curve, and Gaia DR3 astrometry to examine BL Cam across frequency, timing, and astrometric domains. We first pin down the dominant pulsation period through harmonic model selection, $\Delta\chi^2 = +1$ uncertainty scans, and 10-mode pre-whitening, checking directly whether beating between the leading modes accounts for short-term $O-C$ residuals. We then compare the TESS frequency, amplitude, and orbital sideband signature against the multi-year ZTF baseline and the broad-band TAU 8-inch observation, test two P–L calibrations against Gaia DR3 parallax with explicit reddening corrections, and derive BL Cam's bulk physical parameters alongside SX Phe, CY Aqr, and the wider Gaia comparison sample.

---

## 2. Data

Our analysis combines three public archival facilities—the Transiting Exoplanet Survey Satellite (TESS), the Zwicky Transient Facility (ZTF), and Gaia Data Release 3 (DR3), supplemented by stellar metadata from the TESS Input Catalog (TIC v8)—with a local CCD time series acquired using the Tel Aviv University 8-inch campus telescope. All datasets underwent reproducible quality filtering and unit standardization prior to analysis.

### 2.1 TESS Space-Based Photometry

TESS [@ricker2015] monitors $24^\circ \times 96^\circ$ sky sectors continuously for $\sim 27\;\mathrm{d}$ with four $f/1.4$ refractive cameras of $10.5\;\mathrm{cm}$ effective aperture and a broad red-optical bandpass ($600\text{--}1000\;\mathrm{nm}$, effective wavelength $\lambda_{\mathrm{eff}} \approx 786.5\;\mathrm{nm}$). By the Rayleigh criterion $\theta = 1.22\lambda/D$, the diffraction limit is $\sim 1.9''$, which is heavily undersampled by TESS's $\sim 21''\;\mathrm{pixel}^{-1}$ detector scale, so light from nearby stars can blend into a target's aperture. In return, operating from a high-Earth orbit eliminates atmospheric airmass trends, scintillation, seeing variations, and the day–night windowing that affect ground-based photometry.

We retrieved Science Processing Operations Center (SPOC) 2-minute cadence light-curve FITS files from the Mikulski Archive for Space Telescopes (MAST) for three pulsators: BL Cam (TIC 392774261, Sector 19, Camera 2, CCD 2), SX Phe (TIC 224285325, Sector 2), and CY Aqr (TIC 422412568, Sector 42). SPOC 2-minute light-curve products were unavailable for DY Peg, XX Cyg, and AI Vel in the queried observations, so those three stars enter our study only through Gaia DR3 and TIC v8 catalog data.

For each FITS file we selected the Pre-search Data Conditioning Simple Aperture Photometry flux (`PDCSAP_FLUX`) and its associated $1\sigma$ uncertainty (`PDCSAP_FLUX_ERR`), which are already sky-subtracted, corrected for common-mode instrumental systematics, and adjusted for aperture-level dilution. For BL Cam, the optimal SPOC aperture spans 7 pixels and has header crowding metric `CROWDSAP = 0.8562` ($14.4\%$ contamination inside the aperture) and flux fraction `FLFRCSAP = 0.7443`. For reference, the TIC contamination ratio of $0.1284$ corresponds to a target fraction $1/(1 + 0.1284) = 0.8862$ ($11.4\%$ contamination); the small $3\%$ difference arises because `CROWDSAP` integrates over the actual 7-pixel optimal aperture mask rather than a circular catalog radius. By contrast, the high-latitude comparison targets SX Phe and CY Aqr are nearly isolated (`CROWDSAP = 0.9996` and $0.9984$, respectively).

We retained only finite, strictly positive flux and error measurements with quality flag `QUALITY = 0`, rejecting anomalous cadences affected by thruster firings, scattered light, or cosmic rays. For BL Cam, $16{,}730$ of $18{,}052$ raw cadences passed filtering ($1{,}322$ points, or $7.3\%$, removed). The cleaned light curve spans $\mathrm{BTJD} = 1816.0887$ to $1841.0245$ (a $24.94\;\mathrm{d}$ baseline with $19.85\;\mathrm{d}$ of net exposure), where Barycentric TESS Julian Date is defined as $\mathrm{BTJD} = \mathrm{BJD}_{\mathrm{TDB}} - 2457000$ in the Barycentric Dynamical Time scale. The median cadence is $119.999\;\mathrm{s}$, yielding a Nyquist frequency of $f_{\mathrm{Nyq}} = 360.00\;\mathrm{d}^{-1}$. A single gap exceeding $6\;\mathrm{h}$ interrupts the sector between $\mathrm{BTJD} = 1827.6581$ and $1828.9706$ ($1.31\;\mathrm{d}$), corresponding to the mid-sector data downlink at perigee.

Relative fluxes were converted to differential magnitudes relative to the sector median flux $F_{\mathrm{med}}$ ($1363.27\;\mathrm{e}^-\,\mathrm{s}^{-1}$ for BL Cam) using

$$\Delta T = -2500 \log_{10}\!\left(\frac{F}{F_{\mathrm{med}}}\right)\;\mathrm{mmag},$$

and flux errors were propagated in the linear limit via

$$\sigma_{\Delta T} = \frac{2500}{\ln 10}\,\frac{\sigma_F}{F}\;\mathrm{mmag}.$$

Negative $\Delta T$ values correspond to brighter states. For BL Cam, the median single-cadence uncertainty is $6.15\;\mathrm{mmag}$ (mean $6.09\;\mathrm{mmag}$), the raw root-mean-square (RMS) scatter is $69.69\;\mathrm{mmag}$, and the 1st-to-99th percentile amplitude span is $221.07\;\mathrm{mmag}$. Because Poisson photon noise dominates, $\sigma_{\Delta T}$ correlates tightly with $\Delta T$ ($r = 0.924$): brighter epochs have smaller magnitude uncertainties.

### 2.2 ZTF Ground-Based Photometry

To extend the time baseline far beyond a single TESS sector and test wavelength-dependent amplitudes, we queried the Zwicky Transient Facility [@bellm2019] light-curve service at IRSA. ZTF operates the $1.22\;\mathrm{m}$ Samuel Oschin Schmidt telescope ($f/2.44$ optics) at Palomar Observatory with a $47\;\mathrm{deg}^2$ camera and $1''\;\mathrm{pixel}^{-1}$ sampling. At $\lambda \approx 472.3\;\mathrm{nm}$, its Rayleigh diffraction limit is $\theta = 1.22\lambda/D \approx 0.10''$, so observations are atmospheric seeing-limited at $\sim 1\text{--}2''$ yet still well-resolved enough to avoid TESS-scale blending. While the $g$-band query succeeded, concurrent $g,r$ and standalone $r$-band requests timed out at the archive endpoint, leaving us with $g$-band (`zg`, effective wavelength $\approx 472.3\;\mathrm{nm}$) data only.

After filtering for unflagged detections (`catflags = 0`) with finite epochs, magnitudes, and uncertainties, $536$ of $537$ raw measurements remain. They span $\mathrm{HJD} = 2458312.9793$ to $2460968.7573$, a baseline of $2655.78\;\mathrm{d}$ ($7.27\;\mathrm{yr}$) with seasonal gaps. The median brightness is $g = 13.366\;\mathrm{mag}$ (standard deviation $0.124\;\mathrm{mag}$) and the median photometric error is $0.0122\;\mathrm{mag}$ ($12.2\;\mathrm{mmag}$). Note that ZTF reports epochs in Heliocentric Julian Date (`HJD`, UTC-based) rather than $\mathrm{BJD}_{\mathrm{TDB}}$; converting from UTC to TDB introduces an offset of approximately $+69.184\;\mathrm{s}$, while the geometric HJD-to-BJD difference adds up to $\sim 4\;\mathrm{s}$. We therefore analyze TESS and ZTF phase curves independently rather than combining their timestamps directly into a single $O-C$ series. Regarding photometric zero points, Johnson $V$ and Gaia DR3 $G$, $G_{\mathrm{BP}}$, and $G_{\mathrm{RP}}$ are calibrated on the Vega system, ZTF $g$ is on the AB system, and TESS $\Delta T$ is strictly differential relative to the sector median flux.

### 2.3 Gaia DR3 and TIC v8 Catalog Data

We retrieved astrometric, photometric, and astrophysical parameters for all six stars—BL Cam, SX Phe, CY Aqr, DY Peg, XX Cyg, and AI Vel—from Gaia DR3 [@gaia2023] via the archive TAP service. Gaia provides parallax measurements $p$ (and uncertainties $\sigma_p$; note that Gaia DR3 carries a small sky- and magnitude-dependent zero-point offset of a few tens of $\mu\mathrm{as}$ [@lindegren2021], well under $2\%$ of BL Cam's parallax), mean $G$, $G_{\mathrm{BP}}$, and $G_{\mathrm{RP}}$ magnitudes, Galactic coordinates $(l, b)$, Renormalised Unit Weight Error (`RUWE`, for which values above $1.4$ signal astrometric departure from a single-star solution [@lindegren2021]), and GSP-Phot atmospheric parameters ($T_{\mathrm{eff}}$, $\log g$, and $[\mathrm{M/H}]$). Our queried Gaia DR3 table does not include GSP-Phot extinction columns ($A_G$ or $E(G_{\mathrm{BP}} - G_{\mathrm{RP}})$) or asymmetric confidence bounds on $T_{\mathrm{eff}}$ and $\log g$; we handle both omissions explicitly in Section 3.5. BL Cam's Gaia DR3 record also lacks a radial-velocity entry, whereas all five comparison stars have reported radial velocities. Complete catalog values for all six stars are tabulated in Appendix A.

### 2.4 Tel Aviv University 8-Inch CCD Photometry

In addition to archival surveys, we reduced $348$ FITS CCD frames of BL Cam obtained on 2016 November 23 with the Tel Aviv University $203\;\mathrm{mm}$ (8-inch) $f/10$ telescope ($f = 2000\;\mathrm{mm}$) on campus ($32.11^\circ\mathrm{N}, 34.80^\circ\mathrm{E}$), equipped with an SBIG STF-8300 CCD cooled to $-5^\circ\mathrm{C}$ ($3\times 3$ binning, plate scale $1.671''\;\mathrm{pixel}^{-1}$, gain $0.370\;\mathrm{e}^-\,\mathrm{ADU}^{-1}$). Observations used $30\;\mathrm{s}$ exposures through a clear filter (`c1`) with a median cadence of $36.0\;\mathrm{s}$ ($f_{\mathrm{Nyq}} = 1200.0\;\mathrm{d}^{-1}$). For optical light near $550\;\mathrm{nm}$, the telescope's Rayleigh diffraction limit is $\theta = 1.22\lambda/D \approx 0.68''$; in practice, urban campus seeing yields a median stellar FWHM of $4.33\;\mathrm{pixels}$ ($7.23''$).

All images were manually pre-processed in AstroImageJ following the standard observatory CCD reduction procedure: thermal dark current and pixel-sensitivity variations were removed using master dark (`mdark.fits`) and master sky flat-field (`mflat.fits`) frames constructed from the original calibration exposures, and three unclear frames were manually discarded prior to photometry (leaving $348$ calibrated FITS exposures spanning indices 1–350, with indices 46 and 323 absent inside that range). Following calibration, the frames were aligned in batches of $50$ exposures, which accounts for the small discrete pixel offsets (and zero-padded borders) between consecutive batches; frame timestamps are recorded in $\mathrm{BJD}_{\mathrm{TDB}}$. Over the course of the run, BL Cam rose across the sky: airmass dropped from $1.55$ to $1.24$ while the sky background fell from $16{,}939$ to $9{,}548\;\mathrm{ADU}$, making sky subtraction and differential photometry against nearby constant stars essential.

We performed circular aperture photometry with a constant aperture radius $r_{\mathrm{ap}} = 6.5\;\mathrm{pixels}$ ($10.9''$) and local sky annulus $r_{\mathrm{in}} = 10.5$ to $r_{\mathrm{out}} = 15.5\;\mathrm{pixels}$ on BL Cam and three constant field comparison stars (`C1`, `C2`, and `C3`, located at pixel coordinates $(360, 638)$, $(691, 660)$, and $(385, 294)$ on reference frame 152, where BL Cam lies at $(538, 404)$). Flux uncertainties include Poisson noise from target and sky counts plus a nominal $10\;\mathrm{e}^-$ readout noise. Differential magnitudes were computed as $\Delta m = -2500\log_{10}(F_{\mathrm{target}} / F_{\mathrm{comp}}) - m_0$ using the summed flux $F_{\mathrm{comp}} = F_{C1} + F_{C2} + F_{C3}$, normalized to zero median over the run.

Of the $348$ pre-processed frames, $50$ were lost or affected by a meridian flip, and in another $137$ frames either `C1` or `C2` drifted off the zero-padded alignment border introduced by the $50$-frame batch alignment. Retaining only frames with all four unclipped apertures yields $N = 161$ clean exposures (zero outlier rejections) spanning $17{:}01{:}48$–$19{:}16{:}47\;\mathrm{UTC}$ ($\mathrm{BJD}_{\mathrm{TDB}} = 2457716.21474$ to $2457716.30848$), a $2.25\;\mathrm{hr}$ baseline covering $2.40$ pulsation cycles. The median target flux is $30{,}273\;\mathrm{e}^-$ per frame and the median differential uncertainty is $37.35\;\mathrm{mmag}$.

### 2.5 Sample Data Tables

Because the cleaned TESS light curve contains $16{,}730$ rows and the TAU 8-inch run contains $161$ rows, Tables 1 and 2 display only the first eight consecutive measurements from each time series to illustrate their exact formats and initial variability. In Table 1, BL Cam brightens by $208.54\;\mathrm{mmag}$ over $14.0\;\mathrm{min}$ (0.25 of a pulsation cycle) while the photometric error decreases monotonically with increasing flux. The full cleaned CSV tables for TESS, TAU 8-inch, ZTF, Gaia DR3, frequency solutions, and $O-C$ timings are hosted publicly at `https://github.com/Mdanniyel/bl-cam-research`.

**Table 1.** First eight cleaned TESS Sector 19 measurements of BL Cam (full 16,730-row table available on GitHub).

| `BTJD` (d) | `Flux_e_s` ($\mathrm{e}^-\,\mathrm{s}^{-1}$) | `Flux_Err_e_s` ($\mathrm{e}^-\,\mathrm{s}^{-1}$) | `Delta_T_mmag` (mmag) | `Err_mmag` (mmag) |
|---:|---:|---:|---:|---:|
| 1816.088654 | 1307.40 | 7.59 | 45.44 | 6.30 |
| 1816.090043 | 1326.79 | 7.61 | 29.45 | 6.23 |
| 1816.091432 | 1349.24 | 7.62 | 11.23 | 6.13 |
| 1816.092821 | 1395.78 | 7.68 | -25.59 | 5.97 |
| 1816.094210 | 1429.52 | 7.72 | -51.52 | 5.87 |
| 1816.095599 | 1494.37 | 7.78 | -99.69 | 5.65 |
| 1816.096988 | 1551.27 | 7.83 | -140.26 | 5.48 |
| 1816.098377 | 1584.25 | 7.87 | -163.10 | 5.39 |

*Column definitions:* `BTJD` is the mid-exposure timestamp ($\mathrm{BJD}_{\mathrm{TDB}} - 2457000$); `Flux_e_s` is the `PDCSAP_FLUX` brightness in electrons per second; `Flux_Err_e_s` is the $1\sigma$ pipeline flux uncertainty; `Delta_T_mmag` is the differential TESS magnitude relative to the sector median flux ($1363.27\;\mathrm{e}^-\,\mathrm{s}^{-1}$), where negative values indicate brighter flux; and `Err_mmag` is the propagated $1\sigma$ magnitude uncertainty.

**Table 2.** First eight cleaned TAU 8-inch (`c1`, 2016 November 23) differential CCD measurements of BL Cam (full 161-row table available on GitHub).

| `BJD_TDB` (d) | `Airmass` | `Target_e` ($\mathrm{e}^-$) | `CompSum_e` ($\mathrm{e}^-$) | `Delta_mmag` (mmag) | `Err_mmag` (mmag) |
|---:|---:|---:|---:|---:|---:|
| 2457716.214741 | 1.553 | 26491.6 | 451717.1 | -6.94 | 49.38 |
| 2457716.215157 | 1.550 | 25111.5 | 453864.9 | 56.30 | 53.58 |
| 2457716.215574 | 1.548 | 23753.6 | 455014.0 | 119.41 | 56.93 |
| 2457716.215991 | 1.546 | 25884.1 | 452096.7 | 19.17 | 48.94 |
| 2457716.216407 | 1.544 | 25907.0 | 455459.1 | 26.25 | 50.95 |
| 2457716.216824 | 1.542 | 23849.1 | 449841.4 | 102.64 | 53.03 |
| 2457716.217241 | 1.540 | 25121.9 | 451674.2 | 50.60 | 51.84 |
| 2457716.217657 | 1.538 | 25894.8 | 456123.4 | 28.34 | 46.27 |

*Column definitions:* `BJD_TDB` is the mid-exposure barycentric Julian date in TDB; `Airmass` is the atmospheric airmass at BL Cam's elevation; `Target_e` is the sky-subtracted BL Cam aperture count in electrons; `CompSum_e` is the summed sky-subtracted electron count of comparison stars `C1 + C2 + C3`; `Delta_mmag` is the differential clear-band magnitude relative to the run median (negative when brighter); and `Err_mmag` is the propagated $1\sigma$ uncertainty combining Poisson target, sky, and readout noise.

---

## 3. Analysis

We extract pulsation frequencies from the uneven time series, model the dominant waveform with Fourier harmonics, quantify frequency uncertainties, subtract secondary modes, and finally derive BL Cam's distance and bulk physical parameters.

### 3.1 Lomb–Scargle Periodogram and Aliasing

A classical discrete Fourier transform requires uniformly spaced samples, whereas both our TESS light curve (containing a $1.31\;\mathrm{d}$ downlink gap and rejected cadences) and the sparsely sampled ZTF series are unevenly spaced. We therefore compute Lomb–Scargle periodograms [@lomb1976; @scargle1982; @vanderplas2018], which are mathematically equivalent to fitting sinusoids by least squares at each trial frequency $f$. Following VanderPlas [@vanderplas2018], we oversample the frequency grid with $q = 5$ samples per resolution element ($\Delta f = 1/(qT)$, where $T$ is the total baseline). For TESS Sector 19 ($T = 24.94\;\mathrm{d}$), this gives $\Delta f \approx 0.0080\;\mathrm{d}^{-1}$.

Although the 2-minute TESS cadence sets a Nyquist frequency of $360.00\;\mathrm{d}^{-1}$, high-amplitude SX Phe oscillations concentrate their fundamental and significant harmonics well below $150\;\mathrm{d}^{-1}$. We therefore search $0.5\text{--}150.0\;\mathrm{d}^{-1}$ in TESS, computing both the normalized Lomb–Scargle power (for analytical false-alarm probabilities, FAP) and the semi-amplitude spectrum $A(f) = 2\sqrt{P_{\mathrm{PSD}}(f)/N}$. For ZTF, we compute an error-weighted periodogram across $0.5\text{--}35.0\;\mathrm{d}^{-1}$ at $q = 5$ and explicitly evaluate solar ($\pm 1, \pm 2\;\mathrm{d}^{-1}$) and sidereal ($\pm 1.0027379, \pm 2.0054758\;\mathrm{d}^{-1}$) daily aliases produced by ground-based nightly observing windows. In the phase-space test against TESS, we verify whether the highest ZTF peak matches the alias-free TESS frequency rather than one of its diurnal sidebands.

### 3.2 Multi-Harmonic Fourier Fitting, Model Selection, and Overfitting

A single sinusoid rarely reproduces the steep rise and broader minimum of a high-amplitude radial pulsator. Taking the Lomb–Scargle peak as an initial guess for $\omega = 2\pi f_0$, we fit a truncated Fourier harmonic series of order $K$ relative to the sector start time $t_{\mathrm{rel}} = t - t_0$:

$$y(t_{\mathrm{rel}}) = B_0 + \sum_{k=1}^{K} \left[A_k \sin(k\omega t_{\mathrm{rel}}) + B_k \cos(k\omega t_{\mathrm{rel}})\right].$$

We optimize both $\omega$ and the linear coefficients $(B_0, A_1, B_1, \dots, A_K, B_K)$ simultaneously using Levenberg–Marquardt weighted nonlinear least squares, giving $p = 2K + 2$ free parameters and $\nu = N - p$ degrees of freedom. The goodness of fit is quantified by

$$\chi^2 = \sum_{i=1}^{N} \left(\frac{y_i - y(t_i)}{\sigma_i}\right)^2, \qquad \chi^2_{\mathrm{red}} = \frac{\chi^2}{\nu}.$$

Because adding harmonics monotonically reduces (or preserves) $\chi^2$, choosing $K$ by raw $\chi^2$ alone invites overfitting: extra high-order terms begin fitting random photon fluctuations or unrelated signal rather than true waveform asymmetry. We therefore evaluate orders $K \in \{1, 2, 3, 4, 5, 6, 8\}$ using both the Akaike Information Criterion ($\mathrm{AIC} = \chi^2 + 2p$) and the Bayesian Information Criterion ($\mathrm{BIC} = \chi^2 + p\ln N$, where $\ln 16730 = 9.725$). Beyond the true harmonic content, the penalty term $p\ln N$ outweighs the tiny decrease in $\chi^2$, while $\chi^2_{\mathrm{red}}$ itself flattens and eventually climbs as $\nu$ decreases faster than $\chi^2$. We adopt the model minimizing raw BIC as our baseline and also check the sensitivity to rescaling $\chi^2$ by $\chi^2_{\mathrm{red,min}}$ (Section 4.2).

Notice that if $\chi^2_{\mathrm{red}} > 1$ persists after all harmonics are included, that does not automatically imply poor optimization; rather, it flags extra astrophysical variance not represented by a single-frequency model (in BL Cam, secondary non-radial pulsation modes) or underestimated formal errors. Consequently, parameter covariances extracted from the nonlinear fit Jacobian are inflated by $\sqrt{\chi^2_{\mathrm{red}}}$ to reflect the actual residual scatter.

### 3.3 $\chi^2(\omega)$ Uncertainty Scan

To obtain an empirical, distribution-level check on the frequency uncertainty without relying solely on a local Jacobian approximation, we scan $\omega$ across a 401-point grid spanning $\omega_0 \pm 4\sigma_\omega$ at the optimal order $K = 4$, re-optimizing all $2K+1$ linear coefficients at each trial $\omega$. Because unmodeled secondary modes hold the raw minimum reduced chi-squared above unity ($\chi^2_{\mathrm{red,min}} = 3.0740$), we rescale the curve so its minimum sits at one per degree of freedom:

$$\chi^2_{\mathrm{scaled}}(\omega) = \frac{\chi^2(\omega)}{\chi^2_{\mathrm{red,min}}}, \qquad \chi^2_{\mathrm{scaled,min}} = \nu.$$

Note that this rescaling treats the excess variance from unmodeled secondary modes as uncorrelated white noise; in reality those modes beat coherently, so the rescaled interval captures the average residual scale rather than correlated beating biases (examined via simultaneous pre-whitening in Section 4.3). Around a Gaussian likelihood maximum, a $1\sigma$ confidence interval corresponds to $\Delta\chi^2_{\mathrm{scaled}} = \chi^2_{\mathrm{scaled}}(\omega) - \chi^2_{\mathrm{scaled,min}} = +1$. Interpolating the left and right crossings yields $-\Delta\omega$ and $+\Delta\omega$, which we test for parabolic symmetry via $100\% \times |\Delta\omega_+ - \Delta\omega_-| / \langle\Delta\omega\rangle$ and propagate directly to $\pm\Delta f$ and $\pm\Delta P$. As an independent analytical cross-check, we compare against the Montgomery & O'Donoghue [@montgomery1999] white-noise frequency uncertainty formula,

$$\sigma_f^{\mathrm{MO99}} = \sqrt{\frac{6}{N}}\,\frac{\sigma_{\mathrm{res}}}{\pi A_1 T},$$

where $\sigma_{\mathrm{res}}$ is the post-fit residual RMS and $A_1$ is the mode amplitude.

### 3.4 Simultaneous Pre-Whitening

To decompose BL Cam's secondary oscillations, we run iterative pre-whitening over $5.0\text{--}150.0\;\mathrm{d}^{-1}$ ($q = 5$), explicitly excluding frequencies below $5.0\;\mathrm{d}^{-1}$ to prevent residual scattered-light drifts or potential low-frequency $g$-modes from biasing the radial/p-mode extraction (we track the largest low-frequency peak separately before and after pre-whitening). Starting from $f_0$, at each iteration we identify the highest peak in the residual amplitude spectrum, compute the local median noise floor in an annulus $0.15 \le |f - f_{\mathrm{peak}}| \le 2.0\;\mathrm{d}^{-1}$, refine the single sinusoid nonlinearly, and subtract it. Extraction continues up to a 10-mode cap provided the signal-to-noise ratio exceeds the standard Breger et al. [@breger1993] significance criterion ($\mathrm{S/N} \ge 4.0$, with our stopping guard set at $4.5$). Once all 10 candidate frequencies are collected, we re-optimize all 10 frequencies, 20 linear trigonometric coefficients, and the constant offset *simultaneously* via Levenberg–Marquardt nonlinear least squares. Uncertainties are computed from both the Montgomery & O'Donoghue [@montgomery1999] relations and the simultaneous covariance matrix. Each extracted frequency is classified automatically (tolerance $0.02\;\mathrm{d}^{-1}$) as a fundamental mode, an integer harmonic $kf_0$, a pairwise combination $f_a \pm f_b$, or an independent mode.

### 3.5 P–L Distance Derivation and Interstellar Extinction

We convert Gaia DR3 parallaxes directly to geometric distances via $d_{\mathrm{Gaia}} = 1000 / p\;\mathrm{[pc]}$ (where $p$ is in mas), propagating $\sigma_d = 1000\,\sigma_p / p^2$ and computing the distance modulus $\mu = 5\log_{10}(d_{\mathrm{Gaia}}/10)$. Because standard SX Phe P–L relations are calibrated in Johnson $V$, we transform Gaia $G$ magnitudes to $V$ using the Riello et al. [@riello2021] polynomial in color $x = G_{\mathrm{BP}} - G_{\mathrm{RP}}$:

$$G - V = -0.02704 + 0.01424x - 0.2156x^2 + 0.01426x^3,$$

adopting the published transformation scatter $\sigma_{GV} = 0.030\;\mathrm{mag}$.

We apply two independent fundamental-mode SX Phe P–L calibrations: Cohen & Sarajedini [@cohen2012] (hereafter CS12),

$$M_V = (-3.389 \pm 0.090)\log_{10}(P_0\;\mathrm{[d]}) + (-1.640 \pm 0.110),$$

and McNamara [@mcnamara2011] (hereafter Mc11),

$$M_V = -3.725\log_{10}(P_0\;\mathrm{[d]}) - 1.933,$$

adopting a conservative $\pm 0.15\;\mathrm{mag}$ intrinsic scatter for Mc11. For CS12, lacking the published slope–intercept covariance, we propagate $\sigma_{M_V}$ in uncorrelated quadrature as an upper bound.

Because our Gaia DR3 query lacks GSP-Phot extinction columns, we evaluate distances under two assumptions: first with $A_V = 0$, and second with an empirical differential color-excess estimate anchored to SX Phe itself. SX Phe sits at high Galactic latitude ($b = -70.36^\circ$, $d = 82.97\;\mathrm{pc}$) where dust is negligible, and shares nearly identical metallicity with BL Cam ($[\mathrm{M/H}] = -2.09$ vs. $-2.16\;\mathrm{dex}$). Measuring the excess color $E(G_{\mathrm{BP}} - G_{\mathrm{RP}}) = (G_{\mathrm{BP}} - G_{\mathrm{RP}})_\star - (G_{\mathrm{BP}} - G_{\mathrm{RP}})_{\mathrm{SX\;Phe}}$ and applying the $R_V = 3.1$ Galactic extinction law of Wang & Chen [@wang2019] ($A_{G_{\mathrm{BP}}}/A_V = 1.002$, $A_{G_{\mathrm{RP}}}/A_V = 0.589$, giving $A_V / E(G_{\mathrm{BP}} - G_{\mathrm{RP}}) \approx 2.42$) yields an empirical lower-bound estimate of $A_V$ (a lower bound for BL Cam because its Gaia temperature is $251\;\mathrm{K}$ hotter, hence intrinsically bluer, than SX Phe). We assign a conservative systematic uncertainty $\sigma_{A_V} = 0.10\;\mathrm{mag}$ for BL Cam and CY Aqr and propagate total distance errors as

$$\sigma_d = d\,\frac{\ln 10}{5}\sqrt{\sigma_{M_V}^2 + \sigma_{A_V}^2 + \sigma_{GV}^2}.$$

### 3.6 Additional Physical Parameters

Beyond distance, we combine the CS12 absolute magnitude $M_V$, a standard empirical bolometric correction $BC_V = 0.03 \pm 0.02\;\mathrm{mag}$ appropriate for a metal-poor star near $7400\;\mathrm{K}$, and the Gaia DR3 GSP-Phot atmospheric parameters ($T_{\mathrm{eff}} = 7416\;\mathrm{K}$, $\log g = 4.201\;\mathrm{dex}$) with nominal systematic error floors ($\sigma_{T_{\mathrm{eff}}} = 100\;\mathrm{K}$, $\sigma_{\log g} = 0.10\;\mathrm{dex}$) to derive BL Cam's fundamental stellar properties, adopting the IAU 2015 nominal solar constants $M_{\mathrm{bol},\odot} = 4.74$ and $T_{\mathrm{eff},\odot} = 5772\;\mathrm{K}$ [@mamajek2015]:

$$\frac{L}{L_\odot} = 10^{-0.4(M_V + BC_V - M_{\mathrm{bol},\odot})}, \qquad \frac{R}{R_\odot} = \sqrt{\frac{L}{L_\odot}}\left(\frac{T_{\mathrm{eff},\odot}}{T_{\mathrm{eff}}}\right)^2.$$

We estimate the mean density and stellar mass by two routes sharing the derived radius $R$: (i) from the pulsation relation $\bar{\rho}_{\mathrm{puls}}/\bar{\rho}_\odot = (Q/P_0)^2$ and $M_{\star,\mathrm{puls}}/M_\odot = (\bar{\rho}_{\mathrm{puls}}/\bar{\rho}_\odot)(R/R_\odot)^3$, adopting $Q = 0.0325 \pm 0.0015\;\mathrm{d}$ for fundamental-mode metal-poor SX Phe pulsators; and (ii) from the GSP-Phot surface gravity $g = GM_\star/R^2$, giving $\bar{\rho}_{\log g} = 3g/(4\pi GR)$ and $M_{\star,\log g} = gR^2/G$. We cross-check $M_{\mathrm{bol}}$, $L$, $R$, and $M_{\star,\mathrm{puls}}$ using the Mc11 P–L zero point.

### 3.7 $O-C$ Timing and Beat-Wave Analysis

To detect cycle-to-cycle phase modulation in the TESS light curve, we identify brightness maxima (minima in $\Delta T$) with a minimum peak separation of $0.75\,P_0$ and prominence exceeding $80\;\mathrm{mmag}$, then refine each maximum time $t_{\mathrm{max}}$ by fitting a parabola to points within $\pm 0.12\,P_0$ of the peak. Assigning integer cycle numbers $E$ relative to the first maximum, we fit a linear ephemeris $t_{\mathrm{calc}}(E) = T_0 + P_{\mathrm{lin}} E$ by ordinary least squares with parameter covariance and form the timing residuals $O - C = t_{\mathrm{max}} - t_{\mathrm{calc}}$. We then compute a Lomb–Scargle periodogram of the $O-C$ series over $0.05\text{--}5.0\;\mathrm{d}^{-1}$ ($q = 10$), fit a nonlinear sinusoid at the dominant modulation peak, and compare its frequency directly against the beat frequency $f_1 - f_3$ predicted by our pre-whitening solution.

### 3.8 ZTF, TAU 8-Inch Verification, and Software Tools

For ZTF $g$-band photometry, we fit nonlinear harmonic models of order $K = 2$ and $K = 3$ and select the BIC-preferred order ($K = 3$). We compute the fundamental and peak-to-peak amplitude ratios between ZTF $g$ ($472.3\;\mathrm{nm}$) and TESS $T$ ($786.5\;\mathrm{nm}$) and compare them against the blackbody thermal sensitivity ratio $\left(\partial \ln B_\lambda / \partial \ln T\right)_{472.3} / \left(\partial \ln B_\lambda / \partial \ln T\right)_{786.5}$ evaluated at $T_{\mathrm{eff}} = 7416\;\mathrm{K}$. In addition, we search the ZTF $K = 3$ residuals in narrow windows ($\pm 0.001\;\mathrm{d}^{-1}$) around $f_0 \pm 1/(144\;\mathrm{d})$ to test whether the long-baseline data register frequency-modulation (FM) orbital sidebands. We apply the same $q = 5$ Lomb–Scargle periodogram, weighted nonlinear Fourier model selection ($K = 1\text{--}4$), and quadratic vertex maximum-light timing procedure to the TAU 8-inch differential light curve, comparing the resulting `c1` fundamental amplitude against both ZTF $g$ and TESS $T$ and checking the 2016 maximum epoch against the extrapolated TESS Sector 19 linear ephemeris.

All processing, optimization, statistical checks, and plotting were implemented in Python using `NumPy` [@harris2020], `SciPy` [@virtanen2020], `Astropy` [@astropy2022] (including its FITS, coordinate, physical-constant, and `LombScargle` modules), and `Matplotlib` [@hunter2007]. The complete analysis scripts and cleaned data products are available at `https://github.com/Mdanniyel/bl-cam-research`.

---

## 4. Results

### 4.1 TESS Light Curve, Periodogram, and Phase-Folded Waveform

Figure 1 shows the cleaned TESS Sector 19 differential light curve of BL Cam ($N = 16{,}730$) alongside a 12-hour zoom of the opening cycles. The full sector spans $24.94\;\mathrm{d}$ with a single $1.31\;\mathrm{d}$ mid-sector downlink gap ($\mathrm{BTJD} = 1827.66\text{--}1828.97$) and stable peak-to-peak variation of $221.07\;\mathrm{mmag}$ (1st–99th percentile). Even inside the 12-hour zoom, individual cycles are asymmetric—rising steeply to maximum light and declining more gradually—and fluctuate in peak height from roughly $-165\;\mathrm{mmag}$ near $\mathrm{BTJD} = 1816.10$ to $-125\;\mathrm{mmag}$ near $1816.57$, pointing to multimode beating rather than a strictly repeating monoperiodic signal.

![BL Cam TESS Sector 19 PDCSAP light curve (top, N = 16,730, showing the 1.31 d mid-sector downlink gap) and a 12-hour zoom (bottom) resolving individual asymmetric 56.300-minute pulsation cycles with changing peak heights.](../outputs/figures/fig1_bl_cam_lightcurve.png)

**Figure 1.** Cleaned TESS Sector 19 `PDCSAP_FLUX` light curve of BL Cam (`TIC 392774261`, $N = 16{,}730$) in differential magnitude $\Delta T$ relative to the sector median (negative values are brighter). *Top:* full $24.94\;\mathrm{d}$ baseline displaying the single $1.31\;\mathrm{d}$ downlink gap near $\mathrm{BTJD} = 1828$. *Bottom:* 12-hour zoom beginning at $\mathrm{BTJD} = 1816.089$, resolving individual $56.300\;\mathrm{min}$ cycles, their steeper ascending branches, and cycle-to-cycle amplitude variations.

Figure 2 presents the Lomb–Scargle amplitude spectrum across $0.5\text{--}150.0\;\mathrm{d}^{-1}$ and the resulting phase-folded light curve. The spectrum is dominated by a sharp peak at $f_{0,\mathrm{LS}} = 25.5804\;\mathrm{d}^{-1}$ (normalized power $0.9090$, analytical FAP indistinguishable from zero in double precision), followed by clear integer harmonics at $2f_0 \approx 51.155\;\mathrm{d}^{-1}$ and $3f_0 \approx 76.732\;\mathrm{d}^{-1}$, plus a resolved wing peak just below the fundamental at $f_3 \approx 25.25\;\mathrm{d}^{-1}$ and weaker secondary peaks between $30$ and $55\;\mathrm{d}^{-1}$. The $0.0029\;\mathrm{d}^{-1}$ difference between the grid maximum $f_{0,\mathrm{LS}}$ and the nonlinear solution below lies within half a $q = 5$ grid bin ($\Delta f/2 \approx 0.0040\;\mathrm{d}^{-1}$).

Folding the data on the optimal $K = 4$ nonlinear frequency $f_0 = 25.577477 \pm 0.000023\;\mathrm{d}^{-1}$ ($P_0 = 0.03909690 \pm 0.00000004\;\mathrm{d}$, or $56.29953 \pm 0.00005\;\mathrm{min}$) aligns all cycles into an asymmetric curve of model peak-to-peak amplitude $195.36\;\mathrm{mmag}$ (right panels of Figure 2). The $K = 4$ model fits the mean phase curve across the full cycle, but the residual panel shows an RMS scatter of $10.45\;\mathrm{mmag}$—exceeding the median single-cadence photon error of $6.15\;\mathrm{mmag}$—and noticeable vertical broadening near maximum light ($\varphi = 0, 1$), reflecting unmodeled pulsation modes rather than random white noise.

![Lomb-Scargle amplitude spectrum of BL Cam (left, q = 5) highlighting f0, 2f0, 3f0, and f3 = 25.25 d^-1, alongside the phase-folded light curve over two cycles with the K = 4 Fourier fit and its residuals (right).](../outputs/figures/fig2_bl_cam_periodogram_phase.png)

**Figure 2.** *Left:* Lomb–Scargle amplitude spectrum of BL Cam over $0.5\text{--}150.0\;\mathrm{d}^{-1}$ ($q = 5$), marking the fundamental peak $f_0$, harmonics $2f_0$ and $3f_0$, and the nearby non-radial mode $f_3 = 25.25\;\mathrm{d}^{-1}$. *Right:* two-cycle phase-folded TESS light curve ($\varphi = 0$ at maximum light) with the optimal $K = 4$ nonlinear Fourier model ($A_1 = 94.9\;\mathrm{mmag}$, solid curve) and residuals underneath ($\mathrm{RMS} = 10.45\;\mathrm{mmag}$ vs. median $\sigma_{\mathrm{phot}} = 6.15\;\mathrm{mmag}$).

### 4.2 Fourier Model Selection, Overfitting, and $\chi^2(\omega)$ Symmetry

Table 3 summarizes the weighted nonlinear Fourier fits for harmonic orders $K = 1$ through $8$, and Figure 3 visualizes both the model-selection curve and the rescaled $\chi^2(\omega)$ scan. Moving from $K = 1$ to $K = 2$ lowers $\chi^2$ by more than $1.11 \times 10^5$ and cuts the residual RMS from $18.969$ to $10.818\;\mathrm{mmag}$. Adding the third harmonic ($K = 3$) removes another $\Delta\chi^2 = 3{,}478$ ($\Delta\mathrm{BIC} = 3{,}497.7 \to 39.2$). Adding the fourth harmonic ($K = 4$) yields a statistically significant amplitude $A_4 = 0.508 \pm 0.116\;\mathrm{mmag}$ ($4.4\sigma$) and achieves the global BIC minimum ($\Delta\mathrm{BIC} = 0.0$), with $\chi^2_{\mathrm{red}} = 3.0740$ and $\mathrm{RMS} = 10.453\;\mathrm{mmag}$.

**Table 3.** Weighted nonlinear Fourier harmonic model selection for BL Cam (TESS Sector 19, $N = 16{,}730$).

| $K$ | $p$ | $\nu$ | $f_0$ ($\mathrm{d}^{-1}$) | $\chi^2$ | $\chi^2_{\mathrm{red}}$ | RMS (mmag) | $A_K$ (mmag) | $\Delta\mathrm{AIC}$ | $\Delta\mathrm{BIC}$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 4 | 16726 | $25.577420 \pm 0.000047$ | 166085.9 | 9.9298 | 18.969 | $96.285 \pm 0.208$ | +114692.2 | +114630.8 |
| 2 | 6 | 16724 | $25.577472 \pm 0.000024$ | 54933.3 | 3.2847 | 10.818 | $22.132 \pm 0.120$ | +3543.6 | +3497.7 |
| 3 | 8 | 16722 | $25.577477 \pm 0.000023$ | 51455.5 | 3.0771 | 10.459 | $3.916 \pm 0.116$ | +69.8 | +39.2 |
| **4\*** | **10** | **16720** | **$25.577477 \pm 0.000023$** | **51396.8** | **3.0740** | **10.453** | **$0.508 \pm 0.116$** | **+15.1** | **0.0** |
| 5 | 12 | 16718 | $25.577477 \pm 0.000023$ | 51377.7 | 3.0732 | 10.452 | $0.290 \pm 0.116$ | 0.0 | +0.4 |
| 6 | 14 | 16716 | $25.577477 \pm 0.000023$ | 51374.6 | 3.0734 | 10.451 | $0.116 \pm 0.116$ | +1.0 | +16.8 |
| 8 | 18 | 16712 | $25.577477 \pm 0.000023$ | 51369.6 | 3.0738 | 10.451 | $0.090 \pm 0.116$ | +3.9 | +50.6 |

*Notes:* $p = 2K+2$ counts $\omega$, $B_0$, and $K$ sine–cosine pairs; $\nu = N - p$. At $K = 4$ (\*, minimum BIC), the harmonic amplitudes are $A_1 = 94.912 \pm 0.116$, $A_2 = 22.008 \pm 0.117$, $A_3 = 3.915 \pm 0.117$, and $A_4 = 0.508 \pm 0.116\;\mathrm{mmag}$.

Beyond $K = 4$, the model enters clear diminishing returns and overfitting (see the inset in Figure 3, left panel). At $K = 5$, $A_5 = 0.290 \pm 0.116\;\mathrm{mmag}$ ($2.5\sigma$) yields a slight AIC decrease ($\Delta\mathrm{AIC} = -15.1$) but raises raw BIC by $+0.36$ because BIC imposes a stronger complexity penalty ($\ln N = 9.725$ vs. $2$ per parameter). For $K \ge 6$, the added terms fit noise: $A_6 = 0.116 \pm 0.116\;\mathrm{mmag}$ ($1.0\sigma$) and $A_8 = 0.090 \pm 0.116\;\mathrm{mmag}$ ($0.8\sigma$) are consistent with zero, $\chi^2_{\mathrm{red}}$ turns upward from $3.0732$ ($K=5$) to $3.0734$ ($K=6$) and $3.0738$ ($K=8$), and $\Delta\mathrm{BIC}$ climbs to $+16.8$ and $+50.6$. As a sensitivity check, recomputing BIC with the rescaled $\chi^2_{\mathrm{scaled}} = \chi^2 / 3.0740$ slightly favors $K = 3$ over $K = 4$ ($\Delta\mathrm{BIC}_{\mathrm{scaled}} = +0.35$) while strongly disfavoring $K = 5$ ($\Delta\mathrm{BIC}_{\mathrm{scaled}} = +13.2$). We retain $K = 4$ on physical grounds because the $4f_0 \approx 102.3\;\mathrm{d}^{-1}$ harmonic ($A_4 = 0.508 \pm 0.116\;\mathrm{mmag}$, $4.4\sigma$) appears directly above the local noise floor in Figure 4. Across all orders $K \ge 3$, $f_0$ remains stable to six decimal places ($25.577477\;\mathrm{d}^{-1}$).

The right panel of Figure 3 displays the rescaled $\Delta\chi^2_{\mathrm{scaled}}(\omega)$ profile around $\omega_0 = 160.708028\;\mathrm{rad\,d}^{-1}$ ($\chi^2_{\mathrm{scaled,min}} = 16720.0$, $\chi^2_{\mathrm{scaled,red,min}} = 1.000$). Crossing $\Delta\chi^2_{\mathrm{scaled}} = +1$ gives $-\Delta\omega = -1.4676 \times 10^{-4}\;\mathrm{rad\,d}^{-1}$ and $+\Delta\omega = +1.4677 \times 10^{-4}\;\mathrm{rad\,d}^{-1}$, an asymmetry below $0.01\%$. This near-exact parabola confirms Gaussian uncertainty behavior in $\omega$ and yields $\Delta f_- = 2.3358 \times 10^{-5}\;\mathrm{d}^{-1}$ and $\Delta f_+ = 2.3360 \times 10^{-5}\;\mathrm{d}^{-1}$ ($\Delta P_- = 3.571 \times 10^{-8}\;\mathrm{d}$ and $\Delta P_+ = 3.570 \times 10^{-8}\;\mathrm{d}$, or $5.14 \times 10^{-5}\;\mathrm{min}$). The mean scan half-width ($2.336 \times 10^{-5}\;\mathrm{d}^{-1}$) matches the scaled nonlinear covariance estimate ($2.348 \times 10^{-5}\;\mathrm{d}^{-1}$) to within $0.5\%$ and equals $0.877$ of the analytical Montgomery & O'Donoghue [@montgomery1999] estimate ($2.663 \times 10^{-5}\;\mathrm{d}^{-1}$). That factor is expected: the higher harmonics ($2f_0, 3f_0, 4f_0$) carry additional frequency Fisher information scaling as $\sum_k k^2 A_k^2 / A_1^2$, which lowers the theoretical single-sinusoid uncertainty by a factor of $0.901$—close to the observed $0.877$.

![Fourier model selection curve showing reduced chi-squared and RMS plateauing with an upturn at K >= 6 (left, with inset zoom), and rescaled Delta chi-squared scan around omega_0 verifying symmetric +1 crossings (right).](../outputs/figures/fig3_bl_cam_fourier_chi2.png)

**Figure 3.** *Left:* reduced $\chi^2_{\mathrm{red}}$ (blue circles, raw photon errors) and residual RMS (red squares) as a function of Fourier harmonic order $K$. The dashed vertical line marks the BIC-selected optimum $K = 4$; the inset zooms into $K \ge 3$ to show the $\chi^2_{\mathrm{red}}$ upturn for $K \ge 6$ ($\Delta\mathrm{BIC} = +50.6$ at $K = 8$). *Right:* rescaled $\Delta\chi^2_{\mathrm{scaled}}(\omega)$ scan at $K = 4$ showing symmetric $\Delta\chi^2_{\mathrm{scaled}} = +1$ crossings at $\pm 1.468 \times 10^{-4}\;\mathrm{rad\,d}^{-1}$ (asymmetry $< 0.01\%$).

### 4.3 Multi-Mode Pre-Whitening

Simultaneous 10-mode pre-whitening over $5.0\text{--}150.0\;\mathrm{d}^{-1}$ reduces the light-curve RMS from $69.69$ to $8.99\;\mathrm{mmag}$. Table 4 lists the six highest-amplitude modes ($f_1\text{--}f_6$); the complete 10-mode solution including $f_7\text{--}f_{10}$, phases, local noise floors, and both Montgomery & O'Donoghue [@montgomery1999] and covariance uncertainties appears in Appendix B (Table B1). The four additional extracted peaks ($f_7 = 51.39545$, $f_8 = 53.8607$, $f_9 = 47.8827$, and $f_{10} = 32.5469\;\mathrm{d}^{-1}$) all lie between $1.49$ and $2.17\;\mathrm{mmag}$ with $\mathrm{S/N} = 9.9\text{--}14.4$.

**Table 4.** Leading six frequencies extracted by simultaneous 10-mode pre-whitening of BL Cam (TESS Sector 19, $5.0\text{--}150.0\;\mathrm{d}^{-1}$). Full 10-mode table in Appendix B.

| Mode | $f$ ($\mathrm{d}^{-1}$) | $\sigma_f^{\mathrm{MO99}}$ ($\mathrm{d}^{-1}$) | $P$ (min) | $A$ (mmag) | S/N | RMS$_{\mathrm{after}}$ (mmag) | Classification |
|---|---:|---:|---:|---:|---:|---:|---|
| $f_1$ | 25.577334 | 0.000023 | 56.29985 | $94.99 \pm 0.10$ | 71.6 | 18.93 | Fundamental ($f_0$) |
| $f_2$ | 51.155504 | 0.000098 | 28.14946 | $22.11 \pm 0.10$ | 57.0 | 10.81 | Harmonic ($2f_0$) |
| $f_3$ | 25.25293 | 0.00041 | 57.02310 | $5.31 \pm 0.10$ | 20.0 | 10.14 | Independent |
| $f_4$ | 76.73344 | 0.00056 | 18.76626 | $3.89 \pm 0.10$ | 31.9 | 9.76 | Harmonic ($3f_0$) |
| $f_5$ | 46.39245 | 0.00072 | 31.03953 | $3.03 \pm 0.10$ | 18.3 | 9.53 | Independent |
| $f_6$ | 50.82882 | 0.00087 | 28.33039 | $2.49 \pm 0.10$ | 14.3 | 9.36 | Combination ($f_1 + f_3$) |

Adding the secondary modes shifts the simultaneously refined fundamental frequency to $f_1 = 25.577334 \pm 0.000023\;\mathrm{d}^{-1}$, a $-0.000143\;\mathrm{d}^{-1}$ ($-6.1\sigma$) offset from the single-frequency $K = 4$ fit. Rather than physical mode coupling, this shift reflects spectral-window leakage from the close beating mode $f_3$ (and other unresolved peaks) over the finite $24.94\;\mathrm{d}$ baseline; the same leakage explains why allowing the harmonics $f_2$ and $f_4$ to float freely produces tiny offsets from exact $2f_1$ and $3f_1$ ($+0.00084$ and $+0.00144\;\mathrm{d}^{-1}$, respectively, near $f_7 = 51.395\;\mathrm{d}^{-1}$). The independent mode $f_3 = 25.25293 \pm 0.00041\;\mathrm{d}^{-1}$ yields a ratio $f_3/f_1 = 0.9873$—far too close to unity to be a radial overtone—confirming it as a non-radial mode. It agrees within $2.9\sigma$ of the ground-based detection at $25.247 \pm 0.002\;\mathrm{d}^{-1}$ by Zong et al. [@zong2019_2557] and corresponds to the dipole component identified by Szewczuk et al. [@szewczuk2026_9076]. Genuine nonlinear coupling appears in $f_6 = 50.82882\;\mathrm{d}^{-1}$, which sits within $0.0014\;\mathrm{d}^{-1}$ of $f_1 + f_3 = 50.83026\;\mathrm{d}^{-1}$. Meanwhile, the strongest peak in the excluded low-frequency band ($< 5.0\;\mathrm{d}^{-1}$) stays essentially unchanged before ($1.5838\;\mathrm{d}^{-1}$, $2.49\;\mathrm{mmag}$) and after ($1.5838\;\mathrm{d}^{-1}$, $2.26\;\mathrm{mmag}$) pre-whitening, confirming it does not leak from the extracted high-frequency modes.

Figure 4 compares the original spectrum against the residual spectrum after subtracting all 10 modes. Reaching the iteration cap leaves significant power well above the Breger et al. [@breger1993] $\mathrm{S/N} = 4$ threshold: the global median residual amplitude is $0.094\;\mathrm{mmag}$, while the strongest remaining peak sits at $44.132\;\mathrm{d}^{-1}$ ($1.342\;\mathrm{mmag}$, $\mathrm{S/N} = 13.6$), and a narrow peak corresponding to $4f_0 \approx 102.3\;\mathrm{d}^{-1}$ ($\sim 0.48\;\mathrm{mmag}$) rises just above the local threshold, consistent with $A_4 = 0.508\;\mathrm{mmag}$ from Table 3. Thus BL Cam harbors a substantially richer multiperiodic spectrum than 10 modes alone capture.

![Original TESS amplitude spectrum of BL Cam labeling f1 through f6 (top) and residual spectrum after simultaneously subtracting 10 modes compared to the Breger SNR = 4 curve (bottom).](../outputs/figures/fig4_bl_cam_prewhitening.png)

**Figure 4.** *Top:* original TESS Sector 19 amplitude spectrum ($5\text{--}150\;\mathrm{d}^{-1}$) with the six leading modes ($f_1\text{--}f_6$) labeled. *Bottom:* residual amplitude spectrum after simultaneously fitting and subtracting 10 modes ($\mathrm{RMS} = 8.99\;\mathrm{mmag}$), overlaid with the local Breger et al. [@breger1993] $\mathrm{S/N} = 4$ threshold (dashed red curve). Multiple narrow peaks between $20$ and $80\;\mathrm{d}^{-1}$ (and the $4f_0$ harmonic near $102.3\;\mathrm{d}^{-1}$) remain above threshold.

### 4.4 ZTF $g$-Band Verification, Wavelength Ratio, and Orbital Sidebands

Figure 5 shows the $7.27\;\mathrm{yr}$ ZTF $g$-band light curve ($N = 536$) and its phase-folded $K = 3$ Fourier fit. Despite sparse nightly sampling, the wide Lomb–Scargle periodogram ($0.5\text{--}35.0\;\mathrm{d}^{-1}$) unambiguously picks out the true pulsation peak at $f_{0,\mathrm{LS}} = 25.576795\;\mathrm{d}^{-1}$ (power $0.9115$, $\mathrm{FAP} = 1.69 \times 10^{-276}$). As expected for ground-based observing windows, strong $\pm 1\;\mathrm{d}^{-1}$ solar and sidereal daily aliases flank the peak at $60.7\%\text{--}65.1\%$ of its power (with $\pm 2\;\mathrm{d}^{-1}$ aliases at $10.0\%\text{--}15.8\%$; full alias measurements appear in Appendix B, Table B2), yet the true peak clearly exceeds every alias and matches TESS without ambiguity.

![ZTF g-band light curve of BL Cam spanning 7.27 years (left) and phase-folded curve on the ZTF K = 3 nonlinear frequency f0 = 25.5768190 d^-1 with solid red Fourier model (right).](../outputs/figures/fig5_bl_cam_ztf.png)

**Figure 5.** *Left:* cleaned ZTF $g$-band light curve of BL Cam ($N = 536$, median $13.366\;\mathrm{mag}$) spanning $7.27\;\mathrm{yr}$ ($t_0 = 2458313.0\;\mathrm{HJD}$). *Right:* phase-folded curve plotted over two cycles at the ZTF $K = 3$ nonlinear frequency $f_{0,\mathrm{ZTF}} = 25.5768190\;\mathrm{d}^{-1}$ with the fitted harmonic model (solid red curve, $A_{g,1} = 166.6\;\mathrm{mmag}$).

The nonlinear $K = 3$ fit gives $f_{0,\mathrm{ZTF}} = 25.5768190 \pm 0.0000017\;\mathrm{d}^{-1}$ ($P_{0,\mathrm{ZTF}} = 0.0390979034 \pm 0.0000000026\;\mathrm{d}$, or $56.300981 \pm 0.000004\;\mathrm{min}$), $\chi^2_{\mathrm{red}} = 3.445$, and residual $\mathrm{RMS} = 23.20\;\mathrm{mmag}$. The harmonic amplitudes are $A_{g,1} = 166.63 \pm 1.41$, $A_{g,2} = 35.58$, and $A_{g,3} = 4.68\;\mathrm{mmag}$, producing a model peak-to-peak amplitude of $337.65\;\mathrm{mmag}$—consistent with the historical $300\text{--}350\;\mathrm{mmag}$ optical range [@alvarez2011_3070].

Comparing the TESS and ZTF solutions reveals both a small frequency offset and the expected wavelength dependence in amplitude. First, $f_{0,\mathrm{TESS}} - f_{0,\mathrm{ZTF}} = +0.000658\;\mathrm{d}^{-1}$ ($\sim 28\sigma$ relative to the formal TESS single-sector error). The $24.94\;\mathrm{d}$ TESS window covers only $17.3\%$ of a single $144\;\mathrm{d}$ orbital cycle; a fractional Doppler shift of $\Delta f / f_0 = 2.57 \times 10^{-5}$ corresponds to a radial-velocity offset of $v \approx 7.7\;\mathrm{km\,s}^{-1}$, consistent with the reflex velocity scale of BL Cam's $144\;\mathrm{d}$ binary orbit [@fauvaud2010_2748; @szewczuk2026_9076], with minor additional contribution possible from unresolved beating with $f_3$. (Converting `HJD` to `BJD_TDB` shifts the frequency scale by $\lesssim 10^{-8}$ and cannot produce this offset.) Second, comparing the fundamental amplitudes yields $A_{g,1} / A_{T,1} = 1.756 \pm 0.015$ (and model peak-to-peak ratio $1.728$). At $T_{\mathrm{eff}} = 7416\;\mathrm{K}$, a pure Planck blackbody predicts a thermal sensitivity ratio $\left(\partial \ln B_\lambda / \partial \ln T\right)_{472.3\,\mathrm{nm}} / \left(\partial \ln B_\lambda / \partial \ln T\right)_{786.5\,\mathrm{nm}} = 1.549$. Because in-phase radius variation is nearly achromatic and pulls the amplitude ratio downward toward unity, the $+13.3\%$ excess above $1.549$ points instead to residual crowding under-correction in TESS `PDCSAP_FLUX` along with passband-dependent limb darkening and hydrogen-continuum opacity.

A targeted Lomb–Scargle search of the ZTF $K = 3$ residuals in narrow windows around the previously reported orbital spacing $f_0 \pm 1/(144\;\mathrm{d})$ recovers a symmetric pair of frequency-modulation sidebands (Table B2): $f_0 - f_{\mathrm{orb}} = 25.569871\;\mathrm{d}^{-1}$ (offset $-0.006948\;\mathrm{d}^{-1}$, power $0.2379$, $\mathrm{FAP} = 4.53 \times 10^{-28}$) and $f_0 + f_{\mathrm{orb}} = 25.583767\;\mathrm{d}^{-1}$ (offset $+0.006948\;\mathrm{d}^{-1}$, power $0.1765$, $\mathrm{FAP} = 3.49 \times 10^{-19}$). This offset sits well between the annual aliases at $2/365.25 = 0.00548\;\mathrm{d}^{-1}$ and $3/365.25 = 0.00821\;\mathrm{d}^{-1}$ and corresponds to $P_{\mathrm{orb}} = 143.93\;\mathrm{d}$ (with a conservative Rayleigh resolution width of $P_{\mathrm{orb}}^2/T \approx 7.8\;\mathrm{d}$ from $1/T = 0.000377\;\mathrm{d}^{-1}$, though the formal centroid precision is tighter). The average sideband amplitude ($\sim 14.9\;\mathrm{mmag}$ from residual $\mathrm{RMS} = 23.20\;\mathrm{mmag}$) implies a phase-modulation index $\alpha \approx 2A_{\mathrm{sb}}/A_{g,1} \approx 0.18\;\mathrm{rad}$, light-travel-time semi-amplitude $\tau \approx \alpha/(2\pi f_0) \approx 96\;\mathrm{s}$, and projected radial-velocity semi-amplitude $K_1 \approx 15\;\mathrm{km\,s}^{-1}$. Rather than a blind discovery, this targeted check confirms the $144.2\;\mathrm{d}$ binary orbit of Fauvaud et al. [@fauvaud2010_2748] and the $144\;\mathrm{d}$ solution of Szewczuk et al. [@szewczuk2026_9076] directly in the ZTF residuals.

### 4.5 $O-C$ Timing Residuals and the 3.11-Day Beat Wave

From the TESS Sector 19 light curve we measure $597$ times of maximum light over $24.91\;\mathrm{d}$. A linear ephemeris fit yields

$$t_{\mathrm{calc}}(\mathrm{BTJD}) = (1816.100359 \pm 0.000046) + (0.03909669 \pm 0.00000012)\,E,$$

corresponding to $P_{\mathrm{lin}} = 56.29923 \pm 0.00018\;\mathrm{min}$. Figure 6 displays the $O-C$ residuals and their Lomb–Scargle periodogram. The raw residuals scatter from $-138.64$ to $+142.32\;\mathrm{s}$ with $\mathrm{RMS} = 48.87\;\mathrm{s}$, showing a periodic oscillation of roughly eight cycles across the sector.

![O-C residuals for 597 TESS maxima of BL Cam overlaid with the fitted 3.110-day beat sinusoid (top) and its Lomb-Scargle periodogram comparing the observed beat frequency 0.3215 d^-1 with f1 - f3 = 0.3244 d^-1 (bottom).](../outputs/figures/fig6_bl_cam_oc_residuals.png)

**Figure 6.** *Top:* $O-C$ residuals of $597$ times of maximum light from TESS Sector 19 relative to the linear ephemeris ($\mathrm{RMS} = 48.87\;\mathrm{s}$), overlaid with the fitted beat sinusoid ($P_{\mathrm{beat}} = 3.110\;\mathrm{d}$, $A = 34.72\;\mathrm{s}$; solid red curve). *Bottom:* Lomb–Scargle periodogram of the $O-C$ series ($0.05\text{--}5.0\;\mathrm{d}^{-1}$), showing that the dominant peak ($0.3215\;\mathrm{d}^{-1}$, dashed red) coincides closely with the pre-whitening beat prediction $f_1 - f_3 = 0.3244\;\mathrm{d}^{-1}$ ($3.083\;\mathrm{d}$, dotted green).

The $O-C$ periodogram peaks sharply at $f_{\mathrm{beat,LS}} = 0.3230\;\mathrm{d}^{-1}$ (power $0.2509$, $\mathrm{FAP} = 8.52 \times 10^{-34}$). A nonlinear sinusoidal fit yields $f_{\mathrm{beat}} = 0.3215 \pm 0.0015\;\mathrm{d}^{-1}$, period $P_{\mathrm{beat}} = 3.110 \pm 0.015\;\mathrm{d}$, and semi-amplitude $A_{\mathrm{beat}} = 34.72 \pm 2.46\;\mathrm{s}$, lowering the residual RMS from $48.87$ to $42.27\;\mathrm{s}$ (a $13.5\%$ reduction). Both the frequency and amplitude match linear superposition of $f_1$ and $f_3$: the beat frequency differs from $f_1 - f_3 = 0.3244\;\mathrm{d}^{-1}$ ($P_{\mathrm{beat,pred}} = 3.083\;\mathrm{d}$) by $-0.0029\;\mathrm{d}^{-1}$ ($-1.9\sigma$), and the expected timing semi-amplitude $\Delta t_{\mathrm{max}} \approx A_3 / (2\pi f_1 A_1) \approx 30.1\;\mathrm{s}$ agrees with $34.72 \pm 2.46\;\mathrm{s}$ within $1.9\sigma$. Thus interference between the radial fundamental mode $f_1$ and the non-radial mode $f_3$ accounts for the dominant timing wave over the $24.91\;\mathrm{d}$ TESS window. A secondary $O-C$ peak near $4.79\;\mathrm{d}^{-1}$ (power $\sim 0.105$) and the remaining $42.27\;\mathrm{s}$ scatter reflect beating from additional extracted and residual modes; this short TESS baseline cannot independently constrain the $144\;\mathrm{d}$ binary orbit or multi-year secular period drift.

### 4.6 Period–Luminosity Distance vs. Gaia DR3 Parallax

Table 5 compares the P–L distances from CS12 and Mc11 against Gaia DR3 trigonometric parallaxes for all three TESS-observed pulsators (BL Cam, SX Phe, and CY Aqr). The bottom-right panel of Figure 7 plots the BL Cam comparison visually.

**Table 5.** Period–Luminosity distances (CS12 and Mc11) compared with Gaia DR3 parallax distances before ($A_V = 0$) and after empirical differential extinction correction anchored to high-latitude SX Phe.

| Star | $b$ ($^\circ$) | $V$ (mag) | $A_V$ (mag) | $d_{\mathrm{Gaia}}$ (pc) | $d_{\mathrm{CS12}}$ (pc) | Diff. ($\sigma$) | $d_{\mathrm{Mc11}}$ (pc) | Diff. ($\sigma$) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **BL Cam** | $+6.93$ | 13.126 | 0.000 | $679.13 \pm 9.38$ | $997.5 \pm 78.3$ | $+4.04$ | $918.1 \pm 64.7$ | $+3.66$ |
| **BL Cam** | $+6.93$ | 13.126 | $0.739 \pm 0.100$ | $679.13 \pm 9.38$ | **$709.7 \pm 64.6$** | **$+0.47$** | **$653.3 \pm 55.0$** | **$-0.46$** |
| CY Aqr | $-46.92$ | 11.072 | 0.000 | $419.25 \pm 3.48$ | $523.9 \pm 38.1$ | $+2.73$ | $496.8 \pm 35.0$ | $+2.21$ |
| CY Aqr | $-46.92$ | 11.072 | $0.317 \pm 0.100$ | $419.25 \pm 3.48$ | $452.7 \pm 39.0$ | $+0.86$ | $429.4 \pm 36.1$ | $+0.28$ |
| SX Phe | $-70.36$ | 7.309 | 0.000 | $82.97 \pm 0.14$ | $86.3 \pm 6.4$ | $+0.52$ | $81.2 \pm 5.7$ | $-0.30$ |

*Notes:* $V$ magnitudes are transformed from Gaia $G$ via Riello et al. [@riello2021] ($\sigma_{GV} = 0.030\;\mathrm{mag}$). For BL Cam, $M_V = 3.131 \pm 0.168\;\mathrm{mag}$ (CS12) and $3.311\;\mathrm{mag}$ (Mc11); exact agreement with $d_{\mathrm{Gaia}}$ implies $A_V = 0.835\;\mathrm{mag}$ (CS12) and $0.655\;\mathrm{mag}$ (Mc11).

Ignoring interstellar extinction ($A_V = 0$) does not fit the Gaia distance for low-latitude BL Cam ($b = +6.93^\circ$, $l = 141.20^\circ$): CS12 gives $997.5 \pm 78.3\;\mathrm{pc}$ ($+46.9\%$, $+4.04\sigma$) and Mc11 gives $918.1 \pm 64.7\;\mathrm{pc}$ ($+35.2\%$, $+3.66\sigma$). Intermediate-latitude CY Aqr ($b = -46.92^\circ$) shows a smaller tension ($+2.73\sigma$ and $+2.21\sigma$), while nearby, high-latitude SX Phe ($b = -70.36^\circ$) already agrees within $0.52\sigma$ (CS12) and $-0.30\sigma$ (Mc11) without any extinction correction.

This latitude-dependent offset tracks dust reddening qualitatively. Relative to SX Phe ($G_{\mathrm{BP}} - G_{\mathrm{RP}} = 0.3640\;\mathrm{mag}$), BL Cam is redder by $E(G_{\mathrm{BP}} - G_{\mathrm{RP}}) = 0.3054\;\mathrm{mag}$, yielding $A_V = 0.739 \pm 0.100\;\mathrm{mag}$. Applying this correction brings BL Cam's P–L distance to $709.7 \pm 64.6\;\mathrm{pc}$ ($+4.5\%$, $+0.47\sigma$) for CS12 and $653.3 \pm 55.0\;\mathrm{pc}$ ($-3.8\%$, $-0.46\sigma$) for Mc11, bracketing the Gaia DR3 parallax distance ($679.13 \pm 9.38\;\mathrm{pc}$). Two caveats qualify this differential method: first, BL Cam is $251\;\mathrm{K}$ hotter than SX Phe, implying an intrinsic color difference of roughly $-0.06$ to $-0.10\;\mathrm{mag}$ that makes $A_V = 0.739\;\mathrm{mag}$ a lower bound (consistent with true $A_V \sim 0.89\text{--}0.98\;\mathrm{mag}$); second, for CY Aqr at $b = -46.92^\circ$, $E(G_{\mathrm{BP}} - G_{\mathrm{RP}}) = 0.1309\;\mathrm{mag}$ yields $A_V = 0.317 \pm 0.100\;\mathrm{mag}$—reconciling both calibrations to $+0.86\sigma$ and $+0.28\sigma$, yet unexpectedly large for such a high Galactic latitude, suggesting residual intrinsic color mismatch and motivating 3D Galactic dust maps in follow-up work. In addition, BL Cam's elevated `RUWE = 1.551` (above $1.4$; Lindegren et al. [@lindegren2021]) and the small Gaia DR3 parallax zero-point offset could slightly perturb its single-star astrometric distance. Even so, the exact extinction needed to match $679.13\;\mathrm{pc}$ ($0.835\;\mathrm{mag}$ for CS12 and $0.655\;\mathrm{mag}$ for Mc11) falls close to our empirical $0.739\;\mathrm{mag}$ value.

### 4.7 Physical Parameters of BL Cam

Table 6 lists the fundamental physical parameters of BL Cam derived from its pulsation period, CS12 absolute magnitude, and Gaia DR3 GSP-Phot temperature and gravity, along with cross-checks from Mc11 and $\log g$.

**Table 6.** Derived physical parameters of BL Cam from the CS12 P–L calibration, pulsation constant ($Q = 0.0325 \pm 0.0015\;\mathrm{d}$), and Gaia DR3 GSP-Phot parameters ($T_{\mathrm{eff}} = 7416 \pm 100\;\mathrm{K}$, $\log g = 4.201 \pm 0.100\;\mathrm{dex}$).

| Parameter | CS12 + Pulsation / Gaia | Cross-Check |
|---|---|---|
| Bolometric magnitude $M_{\mathrm{bol}}$ (mag) | $3.161 \pm 0.169$ | $3.341$ (Mc11) |
| Luminosity $L$ ($L_\odot$) | $4.28 \pm 0.67$ | $3.63$ (Mc11) |
| Radius $R$ ($R_\odot$) | $1.253 \pm 0.103$ | $1.154$ (Mc11); $1.139$ (TIC v8) |
| Mean density $\bar{\rho}_{\mathrm{puls}}$ ($\bar{\rho}_\odot$) | $0.691 \pm 0.064$ ($0.974\;\mathrm{g\,cm}^{-3}$) | $0.462 \pm 0.113$ ($\log g$; $1.76\sigma$ diff.) |
| Mass $M_{\star,\mathrm{puls}}$ ($M_\odot$) | $1.36 \pm 0.36$ | $1.06$ (Mc11); $0.91 \pm 0.26$ ($\log g$; $1.02\sigma$ diff.) |

The two density and mass estimates are coupled through the shared radius $R = 1.253\;R_\odot$, so the masses are not statistically independent. Their density values agree within $1.76\sigma$ ($\bar{\rho}_{\mathrm{puls}} = 0.691 \pm 0.064\;\bar{\rho}_\odot$ vs. $\bar{\rho}_{\log g} = 0.462 \pm 0.113\;\bar{\rho}_\odot$); the same ratio underlies $M_{\star,\mathrm{puls}} = 1.36 \pm 0.36\;M_\odot$ versus $M_{\star,\log g} = 0.91 \pm 0.26\;M_\odot$ (where the smaller $1.02\sigma$ difference reflects the added $R^3$ and $R^2$ uncertainties propagated in quadrature). The Mc11 pulsation mass ($1.06\;M_\odot$) sits between the two CS12-based values, and both derived radii ($1.253$ and $1.154\;R_\odot$) align closely with the TIC v8 catalog value ($1.139\;R_\odot$). Physically, a mass of $M_\star \approx 0.9\text{--}1.4\;M_\odot$ at $[\mathrm{M/H}] = -2.16\;\mathrm{dex}$ exceeds the $\sim 0.8\;M_\odot$ main-sequence turnoff expected for an old Population II halo star, consistent with the blue-straggler / binary mass-transfer formation channel proposed for SX Phe pulsators [@cohen2012; @szewczuk2026_9076].

### 4.8 Comparison with SX Phe, CY Aqr, and the Gaia Sample

Figure 7 compares the phase-folded TESS light curves of BL Cam, SX Phe, and CY Aqr (top row), plots all six catalog stars on an uncorrected Gaia DR3 H–R diagram (bottom left), and summarizes the BL Cam distance test (bottom right). Table 7 compiles the homogeneous TESS fit parameters for the three time-series stars.

![Phase-folded TESS light curves with K = 4 Fourier fits for BL Cam, SX Phe, and CY Aqr (top), Gaia DR3 H-R diagram for all 6 stars including BL Cam dereddening arrow (bottom left), and BL Cam distance comparison bar chart (bottom right).](../outputs/figures/fig7_comparison_stars.png)

**Figure 7.** *Top:* two-cycle phase-folded TESS light curves and $K = 4$ nonlinear Fourier fits (solid red curves) for BL Cam (left), SX Phe (middle), and CY Aqr (right). *Bottom left:* Gaia DR3 H–R diagram ($M_G$ vs. $T_{\mathrm{eff}}$) showing all six stars at their uncorrected $M_G$; the vertical dashed arrow marks BL Cam's upward shift after applying $A_V \approx 0.74\;\mathrm{mag}$ ($A_G \approx 0.59\;\mathrm{mag}$). *Bottom right:* horizontal bar comparison of BL Cam's Gaia DR3 parallax distance against uncorrected ($A_V = 0$) and reddening-corrected ($A_V = 0.739\;\mathrm{mag}$) CS12 and Mc11 P–L distances.

**Table 7.** Homogeneous TESS 2-minute `PDCSAP_FLUX` and $K = 4$ Fourier fit comparison for BL Cam, SX Phe, and CY Aqr.

| Star | Sector | $N$ | Baseline (d) | `CROWDSAP` | $f_0$ ($\mathrm{d}^{-1}$) | $P_0$ (min) | $A_1$ (mmag) | Model PTP (mmag) | $\chi^2_{\mathrm{red}}$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BL Cam | 19 | 16730 | 24.94 | 0.8562 | $25.577477 \pm 0.000023$ | $56.29953 \pm 0.00005$ | $94.91 \pm 0.12$ | 195.4 | 3.07 |
| SX Phe | 2 | 18283 | 27.41 | 0.9996 | $18.193555 \pm 0.000038$ | $79.14891 \pm 0.00017$ | $141.76 \pm 0.35$ | 312.8 | 19987.2 |
| CY Aqr | 42 | 9603 | 22.82 | 0.9984 | $16.383123 \pm 0.000012$ | $87.89533 \pm 0.00007$ | $196.17 \pm 0.19$ | 475.0 | 75.8 |

The three folded curves show distinct waveform morphologies and single-mode fit residuals:
- **CY Aqr** displays the longest period ($87.90\;\mathrm{min}$) and largest amplitude ($A_1 = 196.17\;\mathrm{mmag}$, model peak-to-peak $475.0\;\mathrm{mmag}$), with a steep, tightly defined asymmetric curve and small residual dispersion relative to its high brightness ($\chi^2_{\mathrm{red}} = 75.8$). The $K = 4$ model fits the waveform closely, missing only fine bump structure near minimum light.
- **SX Phe** ($P_0 = 79.15\;\mathrm{min}$, $A_1 = 141.76\;\mathrm{mmag}$) does not fit a single-frequency $K = 4$ curve ($\chi^2_{\mathrm{red}} = 19987.2$): its peak brightness spreads across roughly $200\;\mathrm{mmag}$ in the folded plot due to both high photometric precision ($T = 7.05\;\mathrm{mag}$) and a strong beating envelope between its dominant radial mode and first overtone.
- **BL Cam** occupies the shortest-period ($56.30\;\mathrm{min}$), lowest-amplitude ($A_1 = 94.91\;\mathrm{mmag}$), and most crowded (`CROWDSAP = 0.8562`) corner of the trio, showing modest phase scatter driven by its lower-amplitude non-radial modes ($\chi^2_{\mathrm{red}} = 3.07$).

The period–mean density scaling also appears directly across the trio's Gaia DR3 parameters: BL Cam has $\log g = 4.201\;\mathrm{dex}$, corresponding to a surface gravity $1.72\times$ higher than SX Phe ($\log g = 3.966$) and $1.68\times$ higher than CY Aqr ($\log g = 3.977$). Combined with its lower intrinsic luminosity on the H–R diagram (Figure 7, bottom left; $M_G \approx 3.86$ uncorrected, shifting near $3.27$ when dereddened by $A_G \approx 0.80\,A_V \approx 0.59\;\mathrm{mag}$, still fainter than SX Phe at $2.66$, CY Aqr at $2.89$, DY Peg at $2.28$, XX Cyg at $1.53$, and AI Vel at $1.51$), BL Cam is smaller and denser, explaining why it oscillates $29\%$ faster than SX Phe and $36\%$ faster than CY Aqr. Finally, BL Cam stands out astrometrically with `RUWE = 1.551` (above the $1.4$ single-star threshold [@lindegren2021]), whereas SX Phe ($0.973$), CY Aqr ($0.968$), XX Cyg ($1.017$), and AI Vel ($0.940$) behave as astrometrically well-behaved single stars (DY Peg lies just below threshold at $1.359$). An elevated `RUWE` is consistent with astrometric wobble from the $144\;\mathrm{d}$ binary companion confirmed by our ZTF sidebands.

### 4.9 Tel Aviv University 8-Inch Ground-Based Light Curve

Figure 8 presents the reduction of the 2016 November 23 TAU 8-inch CCD sequence ($N = 161$ frames, $2.25\;\mathrm{hr}$). The raw background-subtracted electron counts of all three constant comparison stars (`C1`–`C3`, top right) climb steadily by $\sim 25\%$ over the run as airmass decreases from $1.55$ to $1.24$. Dividing BL Cam's flux by the summed comparison flux removes that extinction slope: differential checks on the individual comparison stars remain flat with RMS scatter of $9.7\;\mathrm{mmag}$ (`C1`), $12.2\;\mathrm{mmag}$ (`C2`), and $10.5\;\mathrm{mmag}$ (`C3`) (bottom right). The resulting differential light curve of BL Cam (bottom left) resolves 2.4 asymmetric pulsation cycles with $\mathrm{RMS} = 35.7\;\mathrm{mmag}$ and $\chi^2_{\mathrm{red}} = 0.93$, closely matching the propagated photon, sky, and readout error budget (median $\sigma = 37.4\;\mathrm{mmag}$).

![TAU 8-inch rooftop telescope reduction of BL Cam from 2016-11-23: reference frame with BL Cam and C1-C3 (top left), raw counts rising with falling airmass (top right), differential light curve with K = 3 Fourier fit (bottom left), and comparison star stability vs. airmass (bottom right).](../outputs/figures/fig8_tau_8in_photometry.png)

**Figure 8.** Tel Aviv University 8-inch CCD photometry of BL Cam on 2016 November 23 (`c1` clear filter, $N = 161$). *Top left:* reference frame (frame 152) marking BL Cam (red circle) and constant comparison stars `C1`–`C3` (blue circles). *Top right:* raw sky-subtracted counts rising as atmospheric airmass falls. *Bottom left:* differential light curve ($\mathrm{RMS} = 35.7\;\mathrm{mmag}$, $\chi^2_{\mathrm{red}} = 0.93$) with the $K = 3$ Fourier model ($P = 55.98 \pm 0.28\;\mathrm{min}$) and dotted vertical line at the refined maximum ($\mathrm{BJD}_{\mathrm{TDB}} = 2457716.27340$). *Bottom right:* differential stability of `C1` ($9.7\;\mathrm{mmag}$), `C2` ($12.2\;\mathrm{mmag}$), and `C3` ($10.5\;\mathrm{mmag}$) plotted against falling airmass ($1.55 \to 1.24$, solid gray line).

Figure 9 shows the $q = 5$ Lomb–Scargle periodogram and the phase-folded light curve, and Table 8 reports the weighted Fourier model selection for $K = 1\text{--}4$. The periodogram peaks at $f_{\mathrm{LS}} = 26.60\;\mathrm{d}^{-1}$ ($P = 54.13\;\mathrm{min}$, power $0.804$, $\mathrm{FAP} = 1.16 \times 10^{-52}$). Because the $2.25\;\mathrm{hr}$ baseline gives a broad Rayleigh resolution of $1/T = 10.67\;\mathrm{d}^{-1}$, the TESS fundamental frequency ($25.577\;\mathrm{d}^{-1}$) lies well inside the primary lobe. In the nonlinear Fourier fits (Table 8), moving from $K = 1$ to $K = 2$ drops $\chi^2_{\mathrm{red}}$ from $1.499$ to $0.923$ and BIC from $255.7$ to $173.6$, yielding $P_0 = 55.98 \pm 0.29\;\mathrm{min}$ ($-1.1\sigma$ from TESS $56.300\;\mathrm{min}$), $A_1 = 140.5\;\mathrm{mmag}$, and $A_2 = 37.7\;\mathrm{mmag}$. Adding $K = 3$ yields a noise-level amplitude $A_3 = 3.6\;\mathrm{mmag}$ and pushes $\chi^2_{\mathrm{red}}$ upward to $0.930$ ($\mathrm{BIC} = 182.9$), marking the onset of overfitting; $K = 4$ climbs further to $\chi^2_{\mathrm{red}} = 0.931$ ($\mathrm{BIC} = 191.4$).

![TAU 8-inch q = 5 Lomb-Scargle periodogram peaking at 26.60 d^-1 with TESS f0 = 25.577 d^-1 marked inside the main lobe (left), and 2.4-cycle phase-folded curve overlaid with the K = 3 Fourier fit at A1 = 140.3 mmag (right).](../outputs/figures/fig9_tau_8in_period_phase.png)

**Figure 9.** *Left:* $q = 5$ Lomb–Scargle periodogram of the $2.25\;\mathrm{hr}$ TAU 8-inch light curve, peaking at $26.60\;\mathrm{d}^{-1}$ (dotted green) within the $1/T = 10.67\;\mathrm{d}^{-1}$ Rayleigh lobe around the TESS frequency $25.577\;\mathrm{d}^{-1}$ (dashed red). *Right:* two-cycle phase-folded differential curve covering $2.4$ pulsation cycles, overlaid with the $K = 3$ Fourier curve ($A_1 = 140.3\;\mathrm{mmag}$, solid red).

**Table 8.** Weighted nonlinear Fourier harmonic model selection for the TAU 8-inch clear-filter (`c1`) light curve ($N = 161$, 2016 November 23).

| $K$ | $\nu$ | $f_0$ ($\mathrm{d}^{-1}$) | $P_0$ (min) | $A_1$ (mmag) | $A_K$ (mmag) | PTP (mmag) | RMS (mmag) | $\chi^2_{\mathrm{red}}$ | BIC |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 157 | $25.612 \pm 0.197$ | $56.22 \pm 0.43$ | 138.8 | 138.8 | 277.6 | 45.2 | 1.499 | 255.7 |
| **2\*** | **155** | **$25.722 \pm 0.132$** | **$55.98 \pm 0.29$** | **140.5** | **37.7** | **300.1** | **35.8** | **0.923** | **173.6** |
| 3 | 153 | $25.725 \pm 0.130$ | $55.98 \pm 0.28$ | 140.3 | 3.6 | 296.7 | 35.7 | 0.930 | 182.9 |
| 4 | 151 | $25.721 \pm 0.132$ | $55.98 \pm 0.29$ | 141.1 | 5.2 | 308.6 | 35.5 | 0.931 | 191.4 |

*Note:* \* marks the minimum-BIC and minimum-$\chi^2_{\mathrm{red}}$ model ($K = 2$); $K = 3$ is displayed in Figures 8 and 9 to illustrate the negligible third harmonic.

Combining the three photometric passbands confirms the expected monotonic wavelength–amplitude hierarchy for a temperature-driven pulsator near $7416\;\mathrm{K}$: ZTF $g$ ($\lambda_{\mathrm{eff}} \approx 472\;\mathrm{nm}$, $A_1 = 166.6\;\mathrm{mmag}$, model PTP $337.7\;\mathrm{mmag}$, $1.76\times$ TESS) $>$ TAU 8-inch clear `c1` (broad optical, $K = 3$ value $A_1 = 140.3\;\mathrm{mmag}$, PTP $296.7\;\mathrm{mmag}$, $1.48\times$ TESS; $A_g/A_{c1} = 1.19$; $K = 2$ gives $140.5\;\mathrm{mmag}$) $>$ TESS $T$ ($\lambda_{\mathrm{eff}} \approx 786.5\;\mathrm{nm}$, $A_1 = 94.9\;\mathrm{mmag}$, PTP $195.4\;\mathrm{mmag}$, $1.00\times$ TESS). Finally, the refined 2016 November 23 maximum epoch occurs at $\mathrm{BJD}_{\mathrm{TDB}} = 2457716.27340$ ($E = -28{,}131$ cycles, or $3.01\;\mathrm{yr}$ prior to TESS Sector 19). Extrapolating the single-sector TESS linear ephemeris backward gives $O - C \approx +681\;\mathrm{s}$. Because the propagated formal ephemeris uncertainty alone reaches $E\,\sigma_{P,\mathrm{lin}} \approx 300\;\mathrm{s}$, this $+681\;\mathrm{s}$ offset ($\sim 2.3\sigma$) is consistent with the combined effect of single-sector period uncertainty, the $\sim 144\;\mathrm{d}$ binary light-travel-time orbit ($\tau \sim 96\;\mathrm{s}$), the $3.11\;\mathrm{d}$ beat wave ($\pm 35\;\mathrm{s}$), and long-term secular period drift rather than a strictly constant linear period.

---

## 5. Conclusions

Combining TAU 8-inch campus CCD photometry, TESS Sector 19, ZTF $g$-band, and Gaia DR3 data lets us test BL Cam's basic stellar physics through frequency analysis, timing, multiband amplitudes, and astrometry.

Five findings stand out. First, ignoring extinction biases BL Cam's P–L distance by $+4.04\sigma$ ($+318\;\mathrm{pc}$) relative to Gaia DR3, whereas differential reddening relative to nearly identical-metallicity SX Phe ($A_V = 0.739 \pm 0.100\;\mathrm{mag}$, itself a lower bound) brings CS12 ($709.7 \pm 64.6\;\mathrm{pc}$), Mc11 ($653.3 \pm 55.0\;\mathrm{pc}$), and Gaia ($679.13 \pm 9.38\;\mathrm{pc}$) into $< 0.5\sigma$ alignment—and similarly reconciles CY Aqr ($+0.86\sigma$ and $+0.28\sigma$). Second, simultaneous pre-whitening recovers the non-radial mode $f_3 = 25.25293\;\mathrm{d}^{-1}$ ($f_3/f_1 = 0.9873$) and combination $f_1 + f_3$, while the beat frequency $f_1 - f_3 = 0.3244\;\mathrm{d}^{-1}$ ($3.083\;\mathrm{d}$) and expected timing amplitude ($30.1\;\mathrm{s}$) match the $3.110 \pm 0.015\;\mathrm{d}$, $34.72 \pm 2.46\;\mathrm{s}$ wave in the TESS $O-C$ diagram. Third, despite sparse nightly sampling and strong $\pm 1\;\mathrm{d}^{-1}$ aliases, the $7.27\;\mathrm{yr}$ ZTF $g$-band light curve recovers symmetric residual sidebands at $f_0 \pm 0.006948\;\mathrm{d}^{-1}$ matching the known $144\;\mathrm{d}$ binary orbit [@fauvaud2010_2748; @szewczuk2026_9076]—echoed by BL Cam's elevated Gaia `RUWE = 1.551`. Fourth, the 2016 November 23 TAU 8-inch differential light curve independently reproduces $P_0 = 55.98 \pm 0.29\;\mathrm{min}$ ($K = 2$, minimum BIC), establishes a three-band amplitude hierarchy ($A_{g,1} = 166.6 > A_{c1,1} = 140.3 > A_{T,1} = 94.9\;\mathrm{mmag}$), and supplies a $3.01\;\mathrm{yr}$ earlier maximum timing ($O - C \approx +681\;\mathrm{s}$ vs. the extrapolated single-sector TESS ephemeris). Fifth, BL Cam's extreme metal deficiency ($[\mathrm{M/H}] = -2.16\;\mathrm{dex}$), higher surface gravity ($1.68\text{--}1.72\times$ SX Phe and CY Aqr), and compact radius ($1.15\text{--}1.25\;R_\odot$) account for its $56.30\;\mathrm{min}$ period through $P \propto (G\bar{\rho})^{-1/2}$, yielding $L = 4.28 \pm 0.67\;L_\odot$, $\bar{\rho} = 0.691 \pm 0.064\;\bar{\rho}_\odot$, and $M_\star \approx 0.9\text{--}1.4\;M_\odot$—consistent with a blue-straggler mass above the old halo turnoff.

Several simplifications had minimal impact on our main numbers. The $1.31\;\mathrm{d}$ mid-sector TESS gap and the excluded $< 5\;\mathrm{d}^{-1}$ band barely affect $f_0$ or high-frequency p-modes. Holding the single-frequency TESS fit at $K = 4$ leaves $\chi^2_{\mathrm{red}} = 3.07$ because of unmodeled secondary modes rather than harmonic misfit, and rescaling $\chi^2(\omega)$ accounts for the average residual variance. Keeping ZTF `HJD` separate from TESS `BTJD` likewise avoids clock-system bias in phase folding.

Other constraints limit what this dataset alone can establish. A single $24.94\;\mathrm{d}$ TESS sector is too short to map the $144\;\mathrm{d}$ binary orbit directly via $O-C$ or resolve closely spaced non-radial splittings, while the $2.25\;\mathrm{hr}$ TAU 8-inch run carries a broad $10.67\;\mathrm{d}^{-1}$ Rayleigh width and loses $137$ post-flip frames where `C1/C2` drifted off the alignment border. TESS crowding (`CROWDSAP = 0.8562`) leaves potential residual bias in absolute amplitude ratios across filters and stars. Missing ZTF $r$-band data prevent measuring optical phase lags ($\Delta\phi_{g-r}$) for formal spherical-harmonic mode identification ($l, m$), and the absence of Gaia GSP-Phot extinction values and formal $T_{\mathrm{eff}}/\log g$ error bars forces reliance on an empirical color excess (with CY Aqr's $A_V = 0.317\;\mathrm{mag}$ flagging intrinsic color mismatch) and nominal floors ($\pm 100\;\mathrm{K}$, $\pm 0.10\;\mathrm{dex}$). Finally, SPOC 2-minute products were unavailable for DY Peg, XX Cyg, and AI Vel, limiting the homogeneous TESS comparison to three stars.

Future work can lift each constraint directly. Re-measuring the later $187$ TAU 8-inch frames with flipped or closer comparison stars would extend the 2016 November 23 light curve to nearly $4\;\mathrm{hr}$ ($\sim 4.2$ cycles) and sharpen the local timing anchor. Retrieving additional TESS sectors (or QLP/FFI photometry) will lengthen the space-based baseline and resolve finer splittings. Re-querying ZTF $r$-band alongside $g$-band and converting all timestamps consistently to $\mathrm{BJD}_{\mathrm{TDB}}$ will enable both a unified multi-decade $O-C$ orbital fit and multiband phase-lag mode identification. Incorporating 3D Galactic dust maps will replace the empirical differential reddening assumption, particularly for CY Aqr and BL Cam. High-resolution, phase-resolved spectroscopy can replace nominal GSP-Phot error bars and measure BL Cam's radial-velocity orbit and systemic velocity (currently absent in Gaia DR3). Extending pre-whitening beyond 10 modes with Monte Carlo uncertainty checks will recover the remaining peaks above $\mathrm{S/N} = 4$ in Figure 4.

Across four complementary datasets, this analysis pins down BL Cam's fundamental period to better than one part in $10^6$ (TESS) and one part in $10^7$ (ZTF), reproduces its cycle shape and three-band amplitude hierarchy from the TAU rooftop three years earlier, brings its P–L distance into sub-$0.5\sigma$ agreement with Gaia once Galactic extinction is included, connects its close non-radial mode directly to the $3.11\;\mathrm{d}$ timing wave, and confirms its $144\;\mathrm{d}$ binary orbit in ground-based residual sidebands.

---

## Acknowledgments

This paper includes data collected by the TESS mission, obtained from the Mikulski Archive for Space Telescopes (MAST) at the Space Telescope Science Institute. Funding for the TESS mission is provided by the NASA Science Mission Directorate. Based on observations obtained with the Samuel Oschin Telescope $48\text{-inch}$ at the Palomar Observatory as part of the Zwicky Transient Facility (ZTF) project, supported by the National Science Foundation under Grant No. AST-2034437 and served through the NASA/IPAC Infrared Science Archive (IRSA). This work has made use of data from the European Space Agency (ESA) mission *Gaia* (`https://www.cosmos.esa.int/gaia`), processed by the *Gaia* Data Processing and Analysis Consortium (DPAC). We acknowledge the open-source Python scientific packages that made this analysis possible: `NumPy` [@harris2020], `SciPy` [@virtanen2020], `Astropy` [@astropy2022], and `Matplotlib` [@hunter2007].

---

## References

- Abdel-Sabour, M., Nouh, M. I., Shokry, A., et al. (2022). Photometric and Spectroscopic Analysis of the SX Phe Star BL Cam. *Astrophysics*, 65(4), 456–469. `arXiv:2203.15080`.
- Alvarez, M., Michel, R., Fox-Machado, L., et al. (2011). Spectroscopy of BL Cam – Observations. *RevMexAA(SC)*, XIII Latin American Regional IAU Meeting. `arXiv:1103.3070`.
- Antoci, V., Cunha, M. S., Bowman, D. M., et al. (2019). The first view of $\delta$ Scuti and $\gamma$ Doradus stars with the TESS mission. *MNRAS*, 490(3), 4040–4059. `arXiv:1909.12018`.
- Astropy Collaboration, Price-Whelan, A. M., Lim, P. L., et al. (2022). The Astropy Project: Sustaining and Growing a Community-oriented Open-source Project and the Latest Major Release (v5.0). *ApJ*, 935(2), 167.
- Bellm, E. C., Kulkarni, S. R., Graham, M. J., et al. (2019). The Zwicky Transient Facility: System Overview, Performance, and First Results. *PASP*, 131(995), 018002.
- Breger, M., Stich, J., Garrido, R., et al. (1993). Nonradial pulsation of the delta Scuti star BU Cancri in the Praesepe cluster. *A&A*, 271(2), 482–486.
- Breger, M., & Pamyatnykh, A. (1998). Period Changes of Delta Scuti Stars and Stellar Evolution. *Comm. Asteroseismology*, 100. `arXiv:astro-ph/9802076`.
- Breger, M., Lenz, P., & Pamyatnykh, A. A. (2008). Regularities in the frequency spacings of Delta Scuti stars and the s–f Diagram. *Comm. Asteroseismology*, 157, 56–61. `arXiv:0810.5644`.
- Breger, M., Lenz, P., & Pamyatnykh, A. A. (2009). Toward mode selection in Delta Scuti stars: Regularities in observed and theoretical frequency spectra. *MNRAS*, 396(1), 291–298. `arXiv:0812.0856`.
- Cohen, R. E., & Sarajedini, A. (2012). SX Phoenicis period–luminosity relations and the blue straggler connection. *MNRAS*, 419(1), 342–357.
- Fauvaud, S., Sareyan, J.-P., Ribas, I., et al. (2010). The field high-amplitude SX Phe variable BL Cam: results from a multisite photometric campaign. II. Evidence of a binary – possibly triple – system. *A&A*, 515, A39. `arXiv:1004.2748`.
- Gaia Collaboration, Vallenari, A., Brown, A. G. A., et al. (2023). Gaia Data Release 3: Summary of the content and survey properties. *A&A*, 674, A1.
- Harris, C. R., Millman, K. J., van der Walt, S. J., et al. (2020). Array programming with NumPy. *Nature*, 585(7825), 357–362.
- Hunter, J. D. (2007). Matplotlib: A 2D Graphics Environment. *Comput. Sci. Eng.*, 9(3), 90–95.
- Lian, M., Niu, J.-S., & Xue, H.-F. (2025). CY Aquarii: A Triple System with Twin Companions. *ApJ*, 983(2), 140. `arXiv:2504.14189`.
- Lindegren, L., Klioner, S. A., Hernández, J., et al. (2021). Gaia Early Data Release 3: The astrometric solution. *A&A*, 649, A2.
- Lomb, N. R. (1976). Least-squares frequency analysis of unequally spaced data. *Ap&SS*, 39(2), 447–462.
- Mamajek, E. E., Prsa, A., Torres, G., et al. (2015). IAU 2015 Resolution B3 on Recommended Nominal Conversion Constants for Selected Solar and Planetary Properties. `arXiv:1510.07674`.
- McNamara, D. H. (2011). Delta Scuti, SX Phoenicis, and RR Lyrae Stars in Galaxies and Globular Clusters. *AJ*, 142(4), 110.
- Montgomery, M. H., & O'Donoghue, D. (1999). A derivation of the errors for least squares fitting to time series data. *Delta Scuti Star Newsletter*, 13, 28.
- Niu, J.-S., Liu, Y., & Xue, H.-F. (2023). Uncorrelated Amplitude and Frequency Variations of the Harmonics in SX Phoenicis Star XX Cygni. *AJ*, 166(2), 43. `arXiv:2302.09477`.
- Riello, M., De Angeli, F., Evans, D. W., et al. (2021). Gaia Early Data Release 3: Photometric content and validation. *A&A*, 649, A3.
- Ricker, G. R., Winn, J. N., Vanderspek, R., et al. (2015). Transiting Exoplanet Survey Satellite. *J. Astron. Telesc. Instrum. Syst.*, 1(1), 014003.
- Scargle, J. D. (1982). Studies in astronomical time series analysis. II – Statistical aspects of spectral analysis of unevenly spaced data. *ApJ*, 263, 835–853.
- Szewczuk, W., Daszyńska-Daszkiewicz, J., Walczak, P., & Rodríguez, E. (2026). Asteroseismology of the multiperiodic field SX Phe pulsator BL Camelopardalis. *A&A*, 714, A170. `arXiv:2608.19076`.
- VanderPlas, J. T. (2018). Understanding the Lomb–Scargle Periodogram. *ApJS*, 236(1), 16.
- Virtanen, P., Gommers, R., Oliphant, T. E., et al. (2020). SciPy 1.0: fundamental algorithms for scientific computing in Python. *Nature Methods*, 17(3), 261–272.
- Walczak, P., Daszyńska-Daszkiewicz, J., Niewiadomski, W., & Szewczuk, W. (2026). Asteroseismology of AI Velorum: a prototype of high-amplitude delta Scuti stars. *A&A*, online ahead of print. `arXiv:2611.24796`.
- Wang, S., & Chen, X. (2019). The Optical to Mid-infrared Extinction Law Based on the APOGEE, Gaia DR2, Pan-STARRS1, SDSS, APASS, 2MASS, and WISE Surveys. *ApJ*, 877(2), 116.
- Ziaali, E., de Franciscis, S., Pascual-Granado, J., et al. (2025). A complex network approach to TESS light curves of $\delta$ Sct stars. *A&A*, 702, A99. `arXiv:2509.06780`.
- Zong, P., Esamdin, A., Fu, J. N., et al. (2019). Pulsations of the SX Phe Star BL Camelopardalis. *PASP*, 131(1000), 064202. `arXiv:1904.12557`.

---

## Appendix

### Appendix A: Full Six-Star Gaia DR3 and TIC v8 Catalog Table

Table A1 compiles the Gaia DR3 and TIC v8 parameters for BL Cam and all five comparison pulsators. Absolute Gaia magnitudes $M_G$ are uncorrected for interstellar extinction.

**Table A1.** Gaia DR3 astrometry, photometry, GSP-Phot parameters, and TIC v8 contamination metrics for the six-star sample.

| Star | TIC ID | $l, b$ ($^\circ$) | $p$ (mas) | $d_{\mathrm{Gaia}}$ (pc) | $G$ (mag) | $G_{\mathrm{BP}}-G_{\mathrm{RP}}$ | $M_G$ (mag) | $T_{\mathrm{eff}}$ (K) | $\log g$ | $[\mathrm{M/H}]$ | `RUWE` | RV ($\mathrm{km\,s}^{-1}$) | `contratio` |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BL Cam | 392774261 | 141.20, $+6.93$ | $1.4725 \pm 0.0203$ | $679.13 \pm 9.38$ | 13.016 | 0.669 | 3.856 | 7416 | 4.201 | $-2.163$ | 1.551 | — | 0.1284 |
| SX Phe | 224285325 | 341.37, $-70.36$ | $12.0523 \pm 0.0211$ | $82.97 \pm 0.14$ | 7.259 | 0.364 | 2.665 | 7165 | 3.966 | $-2.090$ | 0.973 | $-25.5 \pm 4.8$ | 0.0004 |
| CY Aqr | 422412568 | 69.23, $-46.92$ | $2.3852 \pm 0.0198$ | $419.25 \pm 3.48$ | 11.001 | 0.495 | 2.888 | 7153 | 3.977 | $-1.969$ | 0.968 | $-26.9 \pm 9.9$ | 0.0044 |
| DY Peg | 218046347 | 90.71, $-39.15$ | $2.4588 \pm 0.0452$ | $406.71 \pm 7.48$ | 10.327 | 0.462 | 2.281 | 7207 | 3.963 | $-1.116$ | 1.359 | $-26.6 \pm 3.6$ | 0.0120 |
| XX Cyg | 233310793 | 92.50, $+14.43$ | $0.8599 \pm 0.0171$ | $1162.92 \pm 23.14$ | 11.854 | 0.500 | 1.526 | 7076 | 3.697 | $-0.557$ | 1.017 | $-100.6 \pm 4.4$ | 0.1764 |
| AI Vel | 81709032 | 260.89, $-5.53$ | $9.9703 \pm 0.0191$ | $100.30 \pm 0.19$ | 6.518 | 0.422 | 1.511 | 7188 | 3.665 | $-1.330$ | 0.940 | $+17.1 \pm 3.0$ | 0.0281 |

### Appendix B: Complete 10-Mode Pre-Whitening and ZTF Alias/Sideband Diagnostics

Table B1 records all 10 simultaneously refined modes from BL Cam's TESS Sector 19 light curve ($5.0\text{--}150.0\;\mathrm{d}^{-1}$), allowing direct comparison of Montgomery & O'Donoghue [@montgomery1999] and covariance frequency uncertainties. Table B2 lists the diurnal aliases and residual FM orbital sidebands identified in the ZTF $g$-band periodograms.

**Table B1.** Complete 10-mode simultaneous pre-whitening solution for BL Cam (TESS Sector 19, final $\mathrm{RMS} = 8.99\;\mathrm{mmag}$, phases referenced to $t_0 = 1816.0887\;\mathrm{BTJD}$).

| Mode | $f$ ($\mathrm{d}^{-1}$) | $\sigma_f^{\mathrm{MO99}}$ ($\mathrm{d}^{-1}$) | $\sigma_f^{\mathrm{NLLS}}$ ($\mathrm{d}^{-1}$) | $P$ (d) | $A$ (mmag) | $\phi_0$ (rad) | Noise (mmag) | S/N | RMS$_{\mathrm{after}}$ | Class |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| $f_1$ | 25.577334 | 0.000023 | 0.000023 | 0.0390971 | $94.99 \pm 0.10$ | $+2.688 \pm 0.001$ | 1.308 | 71.6 | 18.93 | Fundamental ($f_0$) |
| $f_2$ | 51.155504 | 0.000098 | 0.000097 | 0.0195482 | $22.11 \pm 0.10$ | $+1.141 \pm 0.004$ | 0.381 | 57.0 | 10.81 | Harmonic ($2f_0$) |
| $f_3$ | 25.25293 | 0.00041 | 0.00040 | 0.0395994 | $5.31 \pm 0.10$ | $+2.518 \pm 0.018$ | 0.263 | 20.0 | 10.14 | Independent |
| $f_4$ | 76.73344 | 0.00056 | 0.00055 | 0.0130321 | $3.89 \pm 0.10$ | $+0.127 \pm 0.025$ | 0.121 | 31.9 | 9.76 | Harmonic ($3f_0$) |
| $f_5$ | 46.39245 | 0.00072 | 0.00070 | 0.0215552 | $3.03 \pm 0.10$ | $-0.391 \pm 0.032$ | 0.164 | 18.3 | 9.53 | Independent |
| $f_6$ | 50.82882 | 0.00087 | 0.00086 | 0.0196739 | $2.49 \pm 0.10$ | $+1.309 \pm 0.039$ | 0.174 | 14.3 | 9.36 | Combination ($f_1+f_3$) |
| $f_7$ | 51.39545 | 0.00100 | 0.00099 | 0.0194570 | $2.17 \pm 0.10$ | $+0.802 \pm 0.045$ | 0.157 | 13.5 | 9.24 | Independent |
| $f_8$ | 53.8607 | 0.0012 | 0.0012 | 0.0185664 | $1.83 \pm 0.10$ | $+1.717 \pm 0.054$ | 0.127 | 14.4 | 9.15 | Independent |
| $f_9$ | 47.8827 | 0.0012 | 0.0012 | 0.0208844 | $1.85 \pm 0.10$ | $+0.792 \pm 0.053$ | 0.143 | 12.8 | 9.05 | Independent |
| $f_{10}$ | 32.5469 | 0.0015 | 0.0014 | 0.0307249 | $1.49 \pm 0.10$ | $-1.118 \pm 0.066$ | 0.148 | 9.9 | 8.99 | Independent |

**Table B2.** ZTF $g$-band daily alias peaks (relative to main LS peak $25.576795\;\mathrm{d}^{-1}$, power $0.9115$) and residual orbital FM sidebands around $f_{0,\mathrm{ZTF}} = 25.5768190\;\mathrm{d}^{-1}$.

| Feature | Frequency ($\mathrm{d}^{-1}$) | Offset ($\mathrm{d}^{-1}$) | LS Power | Ratio / FAP | Implied $P_{\mathrm{orb}}$ (d) |
|---|---:|---:|---:|---:|---:|
| $k=-2$ sidereal alias | 23.571356 | $-2.0054$ | 0.1439 | 15.8% of peak | — |
| $k=-2$ solar alias | 23.576778 | $-2.0000$ | 0.0927 | 10.2% of peak | — |
| $k=-1$ sidereal alias | 24.574076 | $-1.0027$ | 0.5931 | 65.1% of peak | — |
| $k=-1$ solar alias | 24.576862 | $-0.9999$ | 0.5536 | 60.7% of peak | — |
| $k=+1$ solar alias | 26.576803 | $+1.0000$ | 0.5626 | 61.7% of peak | — |
| $k=+1$ sidereal alias | 26.579514 | $+1.0027$ | 0.5613 | 61.6% of peak | — |
| $k=+2$ solar alias | 27.576812 | $+2.0000$ | 0.0915 | 10.0% of peak | — |
| $k=+2$ sidereal alias | 27.582234 | $+2.0054$ | 0.1253 | 13.7% of peak | — |
| Residual $f_0 - f_{\mathrm{orb}}$ | 25.569871 | $-0.006948$ | 0.2379 | $\mathrm{FAP} = 4.53 \times 10^{-28}$ | 143.93 |
| Residual $f_0 + f_{\mathrm{orb}}$ | 25.583767 | $+0.006948$ | 0.1765 | $\mathrm{FAP} = 3.49 \times 10^{-19}$ | 143.93 |

### Appendix C: Detector Calibration and Reproducibility

Detector calibration differs between the ground-based and archival space-based observations. The 2016 November 23 TAU 8-inch CCD frames were manually pre-processed in AstroImageJ using master dark (`mdark.fits`) and master sky flat-field (`mflat.fits`) frames to remove dark current and pixel-sensitivity variations, with three unclear frames discarded and the remaining $348$ frames aligned in batches of $50$ exposures. Local sky-annulus subtraction and differential division by three constant comparison stars (`C1`–`C3`) were then applied to correct atmospheric extinction. For the archival TESS 2-minute products, standard CCD-level calibrations—bias, dark current, flat-fielding, and background/sky subtraction—are performed automatically by the NASA TESS SPOC pipeline prior to producing `PDCSAP_FLUX`, so no manual dark/flat frames or nearby comparison-star airmass corrections were needed; ZTF PSF photometry is likewise pipeline-calibrated at Palomar.

The analysis scripts, cleaned CSV tables, machine-readable results, and SHA-256 download checksums are archived at `https://github.com/Mdanniyel/bl-cam-research`. All tables, metrics, and figures regenerate directly from the archived raw TESS FITS, TAU 8-inch FITS, ZTF CSV, and Gaia DR3 files without interpolating missing bands or sectors.
