# Photometry, Asteroseismology, and Distance Determination of the Metal-Poor SX Phoenicis Variable BL Camelopardalis

**Yali Beck**\*  
<!-- TODO: confirm group co-authors (if any) and PI / corresponding author name and email before moving to LaTeX/REVTeX 4.2. The general TAU lab guide specifies equal-contribution footnotes for student authors and lists the supervising PI as last and corresponding author (e.g., Sara P. Gandelman for the general lab course; confirm for Astrophysics Lab). -->
*Department of Physics and Astronomy, Tel Aviv University, Tel Aviv, Israel*  
\*These authors contributed equally to this work.  
December 2026

---

## Abstract

Short-period pulsating stars link stellar interior physics with the Galactic distance scale. Here we study the extremely metal-poor SX Phoenicis variable BL Camelopardalis (BL Cam) using Tel Aviv University (TAU) 8-inch CCD photometry, TESS Sector 19 data, ZTF $g$-band monitoring, and Gaia DR3 astrometry. Our 2.25 hr TAU run yields $P_0 = 55.98 \pm 0.29\;\mathrm{min}$ ($A_1 = 140.5\;\mathrm{mmag}$), giving a Cohen & Sarajedini (2012) distance of $603 \pm 49\;\mathrm{pc}$ with Bayestar2019 extinction ($A_V = 1.09 \pm 0.04\;\mathrm{mag}$). TESS refines $P_0 = 56.2995 \pm 0.0001\;\mathrm{min}$ (formal error), isolates a non-radial mode ($f_3/f_1 = 0.9873$), and shows a $3.11 \pm 0.02\;\mathrm{d}$ timing wave matching $1/(f_1 - f_3) = 3.08\;\mathrm{d}$. Over 7.27 yr, ZTF yields $A_{g,1}/A_{T,1} = 1.76 \pm 0.02$ and dominant residual sidebands at $f_0 \pm 0.00695\;\mathrm{d}^{-1}$ ($\sim 144\;\mathrm{d}$ orbit). External extinction maps resolve the $A_V = 0$ overestimate against Gaia DR3 ($679 \pm 9\;\mathrm{pc}$), yielding $L = 4.3 \pm 0.7\;L_\odot$, $R = 1.25 \pm 0.10\;R_\odot$, $\bar{\rho} = 0.69 \pm 0.06\;\bar{\rho}_\odot$, and $M_\star = 1.36 \pm 0.36\;M_\odot$.

---

## 1. Introduction

Measuring the distance to a star without direct geometric parallax requires inferring its intrinsic luminosity $L$ from observable properties. Pulsating variable stars provide one of the most reliable routes to $L$ because their oscillation periods reflect their mean internal densities and bulk stellar structures. Studying these variables across multiple photometric bands and time baselines simultaneously probes stellar structure, binary multiplicity, and the local Galactic distance scale [@breger1998_2076; @cohen2012].

Short-period pulsators occupy the intersection of the classical instability strip with the main sequence near spectral types A and F. Population I stars in this region are classified as $\delta$ Scuti ($\delta$ Sct) variables, whereas their older, metal-poor Population II counterparts are known as SX Phoenicis (SX Phe) stars [@breger1998_2076; @fauvaud2010_2748]. High-amplitude SX Phe stars oscillate primarily in radial pressure ($p$) modes with steep, asymmetric light curves and obey well-calibrated Period–Luminosity (P–L) relations, making them valuable distance indicators for globular clusters, dwarf galaxies, and halo fields [@mcnamara1997; @mcnamara2011; @cohen2012].

BL Camelopardalis (BL Cam, also designated GD 428 and TIC 392774261) is an exceptional member of this class. Discovered to be variable by Berg & Duthie [@berg1977], it is the most metal-poor SX Phe variable known in the Galactic field [@szewczuk2026_9076], with spectroscopic determinations reaching $[\mathrm{Fe/H}] \approx -2.4 \pm 0.2\;\mathrm{dex}$ [@mcnamara1997] (and literature estimates spanning $-1.2$ to $-2.4\;\mathrm{dex}$). It pulsates with a short fundamental period near $56.3\;\mathrm{min}$ and a visual peak-to-peak amplitude of $300\text{--}350\;\mathrm{mmag}$ [@alvarez2011_3070]. Multisite photometry revealed a rich spectrum of secondary non-radial modes alongside the dominant radial oscillation [@fauvaud2010_2748; @breger2008_5644; @breger2008_0856]. Long-term Observed-minus-Calculated ($O - C$) timing studies have produced partly competing orbital and evolutionary interpretations: Fauvaud et al. [@fauvaud2010_2748] reported a secular period increase of $(1/P)\,dP/dt = (161 \pm 3) \times 10^{-9}\;\mathrm{yr}^{-1}$, a $144.2\;\mathrm{d}$ light-travel-time (LTT) modulation from a stellar companion, and a tentative $\sim 3400\;\mathrm{d}$ modulation; Zong et al. [@zong2019_2557] detected a non-radial mode near $25.247 \pm 0.002\;\mathrm{d}^{-1}$ alongside a decreasing period rate and a $14.01\;\mathrm{yr}$ cycle; and Abdel-Sabour et al. [@abdelsabour2022_5080] likewise found a decreasing period. Most recently, Szewczuk et al. [@szewczuk2026_9076] combined TESS and ZTF photometry with Bayesian seismic modeling to identify the radial fundamental mode, a dipole non-radial mode, and the $144\;\mathrm{d}$ binary orbit.

Comparing BL Cam against better-studied field pulsators anchors its properties across the lower instability strip. Space-based surveys with TESS have characterized morphological classes among $\delta$ Sct stars [@ziaali2025_6780] and early short-cadence observations of SX Phe itself [@antoci2019_2018]. SX Phe is a nearby, virtually unreddened prototype exhibiting strong double-mode beating. CY Aquarii (CY Aqr) is a high-amplitude SX Phe star whose 90-year timing record indicates a triple system [@lian2025_4189]. DY Peg, XX Cyg—whose TESS spectrum exhibits the fundamental mode and 19 harmonics [@niu2023_9477]—and the multimode high-amplitude $\delta$ Sct prototype AI Vel [@walczak2026_4796] span slightly higher metallicities and luminosities.

Single-site ground-based campaigns on BL Cam suffer from short baselines, atmospheric extinction variations, and diurnal aliasing at $\pm 1\;\mathrm{d}^{-1}$ that blend closely spaced frequencies, while low-latitude dust extinction ($b = +6.93^\circ$) severely biases optical P–L distances if neglected. In this paper, we report differential CCD photometry of BL Cam acquired with the Tel Aviv University (TAU) 8-inch campus telescope and combine it with archival TESS Sector 19 photometry, 7.27-year ZTF $g$-band monitoring, Gaia DR3 astrometry, and external dust-extinction maps. We extract the pulsation period and derive a P–L distance directly from our TAU measurement, refine the multi-mode spectrum and beat-modulated $O - C$ timing using TESS, test the $144\;\mathrm{d}$ binary orbit and wavelength-dependent amplitudes in ZTF, and evaluate three P–L calibrations and BL Cam's fundamental stellar parameters alongside SX Phe, CY Aqr, and three additional catalog pulsators.

---

## 2. Theory

This section summarizes the physical relations and statistical tools used in our photometric, frequency, timing, and distance analysis. Every equation referenced later in the text is numbered consecutively below.

### 2.1 Stellar Luminosity, Pulsation, and the P–L Relation

The intrinsic luminosity $L$ of a star is related to its observed bolometric flux $F$ and distance $d$ by the inverse-square law,

$$F = \frac{L}{4\pi d^2} \quad \Longrightarrow \quad d = \sqrt{\frac{L}{4\pi F}}, \tag{1}$$

where $d$ assumes isotropic emission and negligible intervening absorption. Treating the photosphere as a spherical radiator of radius $R$ and effective temperature $T_{\mathrm{eff}}$, the Stefan–Boltzmann law gives

$$L = 4\pi R^2 \sigma T_{\mathrm{eff}}^4, \tag{2}$$

where $\sigma$ is the Stefan–Boltzmann constant. In classical pulsating variables, opacity variations in the ionized helium zone (the $\kappa$-mechanism) periodically trap and release radiative energy, driving coherent radial and non-radial oscillations in $R$ and $T_{\mathrm{eff}}$.

To first order, the fundamental radial pulsation period $P$ scales with the stellar free-fall timescale and therefore obeys the period–mean density relation,

$$P \propto \frac{1}{\sqrt{G\bar{\rho}}} \quad \Longleftrightarrow \quad P\sqrt{\frac{\bar{\rho}}{\bar{\rho}_\odot}} = Q, \tag{3}$$

where $G$ is the gravitational constant, $\bar{\rho}$ is the mean stellar density ($\bar{\rho}_\odot$ for the Sun), and $Q$ is the pulsation constant (in days), which depends weakly on internal structure and oscillation mode. Physically, a denser star experiences a stronger gravitational restoring force and completes each cycle faster. Because classical pulsators inhabit a narrow temperature band in the Hertzsprung–Russell (H–R) diagram, higher luminosity corresponds to larger radius and lower mean density, yielding a monotonic Period–Luminosity (P–L) relation. In the Johnson $V$ band, this empirical law is linear in $\log_{10} P$:

$$M_V = a \log_{10}(P\;\mathrm{[d]}) + b, \tag{4}$$

where $M_V$ is the absolute visual magnitude (apparent magnitude at $10\;\mathrm{pc}$), and the slope $a$ and zero point $b$ are calibrated using pulsators of known distance from trigonometric parallax, $d_p\;\mathrm{[pc]} = 1 / p\;\mathrm{[arcsec]}$. For a star of apparent magnitude $m_V$ attenuated by interstellar extinction $A_V$ (in magnitudes), the distance follows from the distance modulus:

$$d = 10^{(m_V - M_V - A_V + 5)/5}\;\mathrm{[pc]}. \tag{5}$$

Omitting $A_V$ makes the star appear fainter than it intrinsically is and systematically overestimates $d$.

### 2.2 Telescope Optics and Differential Photometry

For a telescope of aperture diameter $D$ and focal length $f$, the focal ratio is $f_\# = f/D$, and the diffraction-limited angular resolution at wavelength $\lambda$ is given by the Rayleigh criterion,

$$\theta_{\mathrm{diff}} = 1.22\,\frac{\lambda}{D}. \tag{6}$$

For small ground-based telescopes, atmospheric turbulence ("seeing") typically broadens stellar images well beyond $\theta_{\mathrm{diff}}$, whereas for space-based wide-field cameras like TESS, large pixel scales can undersample the point-spread function and blend neighboring stars.

In CCD aperture photometry, sky-subtracted photon counts (in electrons) for a target star $F_T$ and a constant comparison ensemble $F_c$ yield differential magnitudes relative to a reference zero point $m_0$ (either the run median for relative photometry, or the catalog magnitude $m_c$ of the comparison stars for absolute calibration):

$$m_T(t) = m_0 - 2.5\log_{10}\!\left(\frac{F_T(t)}{F_c(t)}\right), \qquad \sigma_m = \frac{2.5}{\ln 10}\,\frac{\sigma_F}{F}, \tag{7}$$

where $\sigma_F$ combines Poisson photon noise ($\sqrt{N}$), sky background noise, and detector readout noise in quadrature. Dividing $F_T$ by $F_c$ cancels common-mode atmospheric extinction and transparency variations as airmass changes over the night. In this work we express small relative changes in millimagnitudes ($\mathrm{mmag}$; $1\;\mathrm{mmag} = 10^{-3}\;\mathrm{mag}$), where negative values indicate brighter states.

### 2.3 Time-Series Analysis: Lomb–Scargle, Fourier Fitting, and Uncertainty Scans

Standard discrete Fourier transforms assume evenly spaced samples. Because both ground-based runs and space-based light curves with downlink gaps are unevenly sampled, we use the Lomb–Scargle (LS) periodogram [@lomb1976; @scargle1982; @vanderplas2018], which is equivalent to weighted least-squares sinusoidal fitting at each trial frequency $f$. Following VanderPlas [@vanderplas2018], we evaluate the periodogram with $q = 5$ grid points per Rayleigh resolution element ($\Delta f = 1/(qT)$, where $T$ is the total baseline), up to or below the Nyquist limit $f_{\mathrm{Nyq}} = 1/(2\Delta t)$ set by the median sampling interval $\Delta t$. For ground-based data observed roughly every solar ($1\;\mathrm{d}$) or sidereal ($0.9973\;\mathrm{d}$) night, the observing window injects daily alias peaks at $f_0 \pm k\;\mathrm{d}^{-1}$ and $f_0 \pm 1.0027k\;\mathrm{d}^{-1}$ ($k = 1, 2, \dots$).

High-amplitude radial pulsators exhibit asymmetric light curves with steeper rises than declines, requiring a truncated Fourier harmonic series of order $K$ relative to a reference epoch $t_{\mathrm{rel}} = t - t_0$:

$$y(t_{\mathrm{rel}}) = B_0 + \sum_{k=1}^{K}\left[A_k \sin(k\omega t_{\mathrm{rel}}) + B_k \cos(k\omega t_{\mathrm{rel}})\right], \tag{8}$$

where $\omega = 2\pi f_0$ is the angular pulsation frequency, $B_0$ is the mean offset, and $(A_k, B_k)$ are the harmonic coefficients (harmonic amplitude $A_k^{\mathrm{tot}} = \sqrt{A_k^2 + B_k^2}$). The weighted fit minimizes

$$\chi^2 = \sum_{i=1}^{N}\left(\frac{y_i - y(t_i)}{\sigma_i}\right)^2, \qquad \chi^2_{\mathrm{red}} = \frac{\chi^2}{\nu}, \tag{9}$$

where $N$ is the number of data points, $p = 2K + 2$ is the number of free parameters, and $\nu = N - p$ is the number of degrees of freedom. Because adding harmonics can only decrease or preserve $\chi^2$, selecting $K$ from raw $\chi^2$ invites overfitting (modeling random noise rather than true waveform shape). We penalize model complexity using the Akaike Information Criterion ($\mathrm{AIC} = \chi^2 + 2p$) and the Bayesian Information Criterion ($\mathrm{BIC} = \chi^2 + p\ln N$), adopting the order $K$ minimizing BIC. If unmodeled secondary modes hold $\chi^2_{\mathrm{red,min}} > 1$, we rescale the profile chi-squared curve around its minimum so that the minimum reduced value equals unity:

$$\chi^2_{\mathrm{scaled}}(\omega) = \frac{\chi^2(\omega)}{\chi^2_{\mathrm{red,min}}}. \tag{10}$$

At each trial $\omega$, all $2K+1$ linear coefficients are re-optimized. Around a Gaussian likelihood maximum, a formal $1\sigma$ statistical interval corresponds to $\Delta\chi^2_{\mathrm{scaled}} = +1$, giving lower and upper half-widths $-\Delta\omega$ and $+\Delta\omega$. We check this interval against the analytical single-sinusoid white-noise frequency uncertainty of Montgomery & O'Donoghue [@montgomery1999],

$$\sigma_f^{\mathrm{MO99}} = \sqrt{\frac{6}{N}}\,\frac{\sigma_{\mathrm{res}}}{\pi A_1 T}, \tag{11}$$

where $\sigma_{\mathrm{res}}$ is the post-fit residual RMS and $A_1$ is the fundamental amplitude. Note that both Eq. (10) and Eq. (11) assume uncorrelated residuals; when close secondary modes or orbital Doppler shifts are present, the true systematic uncertainty can substantially exceed the formal statistical error.

### 2.4 Pre-Whitening, Mode Beating, and Orbital Sidebands

When multiple oscillation modes are present, iterative pre-whitening identifies the dominant peak in the residual amplitude spectrum, refines it nonlinearly, and subtracts it until no peak exceeds the Breger et al. [@breger1993] empirical significance criterion ($\mathrm{S/N} \ge 4.0$ relative to the local median noise floor). All extracted frequencies and amplitudes are then optimized simultaneously to reduce sequential bias.

Two nearby modes of frequencies $f_1, f_3$ and amplitudes $A_1 \gg A_3$ interfere at the beat frequency $f_{\mathrm{beat}} = |f_1 - f_3|$ (beat period $P_{\mathrm{beat}} = 1/f_{\mathrm{beat}}$). In the Observed-minus-Calculated ($O - C$) diagram of times of maximum light ($O - C = t_{\mathrm{max}} - (T_0 + P_{\mathrm{lin}} E)$, where $E$ is the integer cycle number and $T_0$ is the reference maximum epoch), this interference shifts the apparent peak time sinusoidally with semi-amplitude

$$\Delta t_{\mathrm{max}} \approx \frac{A_3}{2\pi f_1 A_1}. \tag{12}$$

Separately, if a pulsating star orbits a companion with orbital period $P_{\mathrm{orb}} = 1/f_{\mathrm{orb}}$, the changing distance introduces a periodic light-travel-time (LTT) phase modulation $\Delta\phi(t) = \alpha\sin(2\pi f_{\mathrm{orb}} t + \phi_{\mathrm{orb}})$, where $\alpha = 2\pi f_0 \tau$ and $\tau = a_1 \sin i / c$ is the projected LTT semi-amplitude. For small modulation ($\alpha \ll 1$), a frequency-modulated sinusoid splits into symmetric orbital sidebands at $f_0 \pm f_{\mathrm{orb}}$ with amplitude $A_{\mathrm{sb}} \approx (\alpha/2) A_1$, allowing estimation of $\tau$ and the projected radial-velocity semi-amplitude $K_1 = 2\pi f_{\mathrm{orb}} c\tau$ from

$$\alpha \approx \frac{2 A_{\mathrm{sb}}}{A_1}, \qquad \tau \approx \frac{\alpha}{2\pi f_0}, \qquad K_1 \approx 2\pi f_{\mathrm{orb}} c \tau. \tag{13}$$

For a star of temperature $T_{\mathrm{eff}}$ whose pulsation is dominated by thermal flux changes at two effective wavelengths $\lambda_1$ and $\lambda_2$, differentiating the Planck function $B_\lambda(T)$ predicts an amplitude ratio

$$\frac{A_{\lambda_1}}{A_{\lambda_2}} \approx \frac{(\partial \ln B_\lambda / \partial \ln T)_{\lambda_1}}{(\partial \ln B_\lambda / \partial \ln T)_{\lambda_2}}, \qquad \frac{\partial \ln B_\lambda}{\partial \ln T} = \frac{x e^x}{e^x - 1}, \quad x = \frac{hc}{\lambda k_B T_{\mathrm{eff}}}, \tag{14}$$

where $h$ is Planck's constant, $c$ is the speed of light, and $k_B$ is Boltzmann's constant. Shorter wavelengths therefore display larger pulsation amplitudes.

### 2.5 Physical Stellar Parameters

Combining the P–L absolute visual magnitude $M_V$, a bolometric correction $BC_V$, and the IAU 2015 nominal solar constants $M_{\mathrm{bol},\odot} = 4.74$ and $T_{\mathrm{eff},\odot} = 5772\;\mathrm{K}$ [@mamajek2015] yields the stellar luminosity and radius from Eq. (2):

$$\frac{L}{L_\odot} = 10^{-0.4(M_V + BC_V - M_{\mathrm{bol},\odot})}, \qquad \frac{R}{R_\odot} = \sqrt{\frac{L}{L_\odot}}\left(\frac{T_{\mathrm{eff},\odot}}{T_{\mathrm{eff}}}\right)^2. \tag{15}$$

Mean density and stellar mass follow along two partially coupled routes sharing $R$: from the pulsation relation [Eq. (3)], $\bar{\rho}_{\mathrm{puls}}/\bar{\rho}_\odot = (Q/P_0)^2$ and $M_{\star,\mathrm{puls}}/M_\odot = (\bar{\rho}_{\mathrm{puls}}/\bar{\rho}_\odot)(R/R_\odot)^3$; and from the surface gravity $g = GM_\star/R^2$,

$$\bar{\rho}_{\log g} = \frac{3g}{4\pi G R}, \qquad M_{\star,\log g} = \frac{gR^2}{G}. \tag{16}$$

Note that $\bar{\rho}_{\log g}$ scales as $g/R$, not $g$ alone, so both $R$ and $g$ enter the comparison against $\bar{\rho}_{\mathrm{puls}}$.

---

## 3. Experimental and Observational Setup

Our primary experiment consists of dedicated ground-based CCD photometry of BL Cam obtained at the Tel Aviv University campus observatory. We complement these local measurements with three public archival resources—TESS space photometry, ZTF ground-based survey photometry, and Gaia DR3 astrometry (plus TIC v8 metadata)—and external Galactic dust maps. All data-processing, fitting, and plotting scripts, along with cleaned CSV tables and SHA-256 download checksums, are publicly available at `https://github.com/Mdanniyel/bl-cam-research`.

```mermaid
flowchart LR
    subgraph TAU["TAU 8-inch Campus Observatory (2016 Nov 23)"]
        T1["203 mm f/10 Reflector\n(f = 2000 mm, c1 clear)"] --> T2["SBIG STF-8300 CCD\n(-5 °C, 3×3 bin, 1.67''/px)"]
        T2 --> T3["AstroImageJ Calibration\n(Master Dark & Sky Flat)"]
        T3 --> T4["50-frame Batch Alignment\n& Circular Aperture Photometry\n(r_ap = 6.5 px; C1–C3)"]
    end
    subgraph ARCH["Archival Surveys & Catalogs"]
        A1["TESS Sector 19\n(SPOC 2-min, PDCSAP_FLUX)"]
        A2["ZTF g-band\n(1.22 m Schmidt, 7.27 yr)"]
        A3["Gaia DR3 & TIC v8\n(Parallax, G/BP/RP, T_eff, log g)"]
        A4["Dust Maps\n(Bayestar2019 & S&F 2011)"]
    end
    T4 --> P["Python Pipeline\n(NumPy / SciPy / Astropy / Matplotlib)\nLomb–Scargle, Fourier K, χ²(ω),\nPre-whitening, O−C, P–L & L/R/ρ/M"]
    A1 --> P
    A2 --> P
    A3 --> P
    A4 --> P
```

*Schematic diagram of the observational setup and analysis workflow. The TAU 8-inch optical path and manual CCD reduction (left) provide the local measurement, while TESS, ZTF, Gaia DR3, and dust maps (bottom left) extend the baseline, wavelength coverage, and absolute distance calibration.*

### 3.1 TAU 8-Inch Telescope and CCD Reduction

BL Cam was observed on 2016 November 23 from the Tel Aviv University campus rooftop ($32.11^\circ\mathrm{N}, 34.80^\circ\mathrm{E}$) using a $203\;\mathrm{mm}$ (8-inch) $f/10$ reflector ($f = 2000\;\mathrm{mm}$). The camera was an SBIG STF-8300M CCD cooled to $-5^\circ\mathrm{C}$ to suppress thermal dark current, operated in $3 \times 3$ binning mode (plate scale $1.67''\;\mathrm{pixel}^{-1}$, gain $0.37\;\mathrm{e}^-\,\mathrm{ADU}^{-1}$, nominal readout noise $10\;\mathrm{e}^-$). We obtained $30\;\mathrm{s}$ exposures through a single clear filter (`c1`) at a median cadence of $36.0\;\mathrm{s}$ ($f_{\mathrm{Nyq}} = 1200\;\mathrm{d}^{-1}$). At $\lambda \approx 550\;\mathrm{nm}$, Eq. (6) gives a diffraction limit of $\theta_{\mathrm{diff}} \approx 0.68''$, whereas urban campus seeing produced a median stellar FWHM of $4.33\;\mathrm{pixels}$ ($7.23''$).

Images were manually calibrated in AstroImageJ using a master dark frame (`mdark.fits`, average-combined) and a master sky flat-field frame (`mflat.fits`, median-combined with gradient removal). Three unclear frames were flagged for manual removal during visual inspection (leaving $348$ calibrated FITS exposures; within file indices 1–350, indices 46 and 323 are absent).<!-- TODO: confirm whether a third frame outside 1–350 (e.g., 351) was removed or only indices 46 and 323 were dropped. --> To track slow telescope drift while reducing software memory load, frames were aligned in consecutive batches of $50$ exposures, introducing small discrete pixel offsets and zero-padded borders between batches. Timestamps are recorded in $\mathrm{BJD}_{\mathrm{TDB}}$. Over the sequence, BL Cam climbed across the sky from airmass $1.55$ to $1.24$ while the median sky background declined from $16{,}939$ to $9{,}548\;\mathrm{ADU}$.

Constant-radius circular aperture photometry was performed on BL Cam and three non-varying comparison stars (`C1`, `C2`, and `C3`, located at pixel coordinates $(360, 638)$, $(691, 660)$, and $(385, 294)$ on reference frame 152, with BL Cam at $(538, 404)$) using aperture radius $r_{\mathrm{ap}} = 6.5\;\mathrm{pixels}$ ($10.9''$) and sky annulus $r_{\mathrm{in}} = 10.5$ to $r_{\mathrm{out}} = 15.5\;\mathrm{pixels}$. Flux errors include target Poisson noise, local sky variance, and $10\;\mathrm{e}^-$ readout noise. Differential magnitudes were formed using the summed comparison flux $F_{\mathrm{comp}} = F_{C1} + F_{C2} + F_{C3}$ relative to the run median. Of the $348$ calibrated frames, $50$ were lost or affected by a meridian flip, and $137$ lost `C1` or `C2` over the zero-padded border introduced by the $50$-frame batch alignment. Retaining only exposures with all four unclipped apertures yields $N = 161$ clean frames (zero outlier rejections), spanning $17{:}01{:}48$–$19{:}16{:}47\;\mathrm{UTC}$ ($\mathrm{BJD}_{\mathrm{TDB}} = 2457716.2147\text{--}2457716.3085$, $2.25\;\mathrm{hr}$, $2.40$ pulsation cycles) with a median target count of $30{,}273\;\mathrm{e}^-$ and median single-frame error of $37.4\;\mathrm{mmag}$. Because only a single clear filter was acquired and the raw WCS-solved frames are not archived inside the GitHub repository, absolute zero-point calibration of `C1`–`C3` against APASS/Gaia is not yet performed; we therefore report relative $\Delta m$ for the TAU light curve and note this explicitly as an observational limitation.

### 3.2 Archival Space, Ground, and Catalog Data

- **TESS (MAST, SPOC 2-min cadence):** TESS [@ricker2015] observes $24^\circ \times 96^\circ$ sectors for $\sim 27\;\mathrm{d}$ using four $f/1.4$ refractive cameras ($D = 10.5\;\mathrm{cm}$, $\lambda_{\mathrm{eff}} \approx 786.5\;\mathrm{nm}$, $\theta_{\mathrm{diff}} \approx 1.9''$, plate scale $\sim 21''\;\mathrm{pixel}^{-1}$). We retrieved `PDCSAP_FLUX` and `PDCSAP_FLUX_ERR` (pipeline-calibrated for bias, dark, flat, sky background, common-mode systematics, and aperture crowding dilution) for BL Cam (Sector 19, Camera 2, CCD 2; 7-pixel aperture, `CROWDSAP = 0.856`, `FLFRCSAP = 0.744`), SX Phe (Sector 2; `CROWDSAP = 0.9996`), and CY Aqr (Sector 42; `CROWDSAP = 0.9984`). SPOC 2-minute products for DY Peg, XX Cyg, and AI Vel are not included. Filtering for finite, positive fluxes with `QUALITY = 0` keeps $16{,}730$ of $18{,}052$ BL Cam cadences ($24.94\;\mathrm{d}$ baseline, $19.85\;\mathrm{d}$ net exposure, median cadence $120.0\;\mathrm{s}$, $f_{\mathrm{Nyq}} = 360.0\;\mathrm{d}^{-1}$, one $1.31\;\mathrm{d}$ mid-sector downlink gap at $\mathrm{BTJD} = 1827.66\text{--}1828.97$, where $\mathrm{BTJD} = \mathrm{BJD}_{\mathrm{TDB}} - 2457000$).
- **ZTF (IRSA):** ZTF [@bellm2019] operates the $1.22\;\mathrm{m}$ $f/2.44$ Samuel Oschin Schmidt telescope at Palomar Observatory ($1''\;\mathrm{pixel}^{-1}$, seeing-limited at $\sim 1\text{--}2''$). We use the $g$-band (`zg`, $\lambda_{\mathrm{eff}} \approx 472.3\;\mathrm{nm}$, AB system) light curve ($536$ of $537$ detections with `catflags = 0`), spanning $\mathrm{HJD}_{\mathrm{UTC}} = 2458313.0\text{--}2460968.8$ ($2655.8\;\mathrm{d}$, or $7.27\;\mathrm{yr}$; median $g = 13.37\;\mathrm{mag}$, median error $12.2\;\mathrm{mmag}$). ZTF $r$-band data are not included in this work. Because ZTF reports `HJD_UTC` rather than `BJD_TDB` (a $\sim 69\;\mathrm{s}$ UTC-to-TDB offset plus up to $\sim 4\;\mathrm{s}$ geometric difference), we analyze ZTF and TESS phase curves separately.
- **Gaia DR3 and TIC v8:** We retrieved astrometry, photometry ($G, G_{\mathrm{BP}}, G_{\mathrm{RP}}$ on the Vega system), Galactic coordinates $(l,b)$, `RUWE`, and GSP-Phot stellar parameters ($T_{\mathrm{eff}}, \log g, [\mathrm{M/H}]$) for all six stars from Gaia DR3 [@gaia2023] and crowding ratios from TIC v8. Because GSP-Phot extinction columns were absent from the initial query (and the Gaia TAP service returned HTTP 503 during re-query), we obtain independent reddening values from the 3D Bayestar2019 dust map [@green2019] as quoted for BL Cam by Szewczuk et al. [@szewczuk2026_9076] ($E(B-V) = 0.350 \pm 0.014\;\mathrm{mag}$, giving $A_V = 3.1\,E(B-V) = 1.09 \pm 0.04\;\mathrm{mag}$) and the Schlafly & Finkbeiner [@schlafly2011] Galactic dust map via IRSA for the high-latitude comparison stars (and BL Cam's total line-of-sight upper bound). Full catalog parameters are listed in Appendix A.

### 3.3 Software and Sample Data Tables

All analysis and plotting were carried out in Python using `NumPy` [@harris2020], `SciPy` [@virtanen2020], `Astropy` [@astropy2022], and `Matplotlib` [@hunter2007]. Tables 1 and 2 display the first eight cleaned rows of the TAU 8-inch and TESS Sector 19 datasets to illustrate their formats; complete CSV files reside on GitHub.

**Table 1.** First eight cleaned TAU 8-inch (`c1` clear filter, 2016 November 23) differential CCD measurements of BL Cam ($N = 161$ rows total on GitHub). `BJD_TDB` is mid-exposure time, `Airmass` is atmospheric airmass, `Target_e` and `CompSum_e` are sky-subtracted electron counts for BL Cam and `C1 + C2 + C3`, `Delta_mmag` is differential magnitude relative to the run median (negative when brighter), and `Err_mmag` is the propagated $1\sigma$ uncertainty.

| `BJD_TDB` (d) | `Airmass` | `Target_e` ($\mathrm{e}^-$) | `CompSum_e` ($\mathrm{e}^-$) | `Delta_mmag` (mmag) | `Err_mmag` (mmag) |
|---:|---:|---:|---:|---:|---:|
| 2457716.2147 | 1.553 | 26,492 | 451,717 | $-6.9$ | 49.4 |
| 2457716.2152 | 1.550 | 25,112 | 453,865 | $+56.3$ | 53.6 |
| 2457716.2156 | 1.548 | 23,754 | 455,014 | $+119.4$ | 56.9 |
| 2457716.2160 | 1.546 | 25,884 | 452,097 | $+19.2$ | 48.9 |
| 2457716.2164 | 1.544 | 25,907 | 455,459 | $+26.3$ | 51.0 |
| 2457716.2168 | 1.542 | 23,849 | 449,841 | $+102.6$ | 53.0 |
| 2457716.2172 | 1.540 | 25,122 | 451,674 | $+50.6$ | 51.8 |
| 2457716.2177 | 1.538 | 25,895 | 456,123 | $+28.3$ | 46.3 |

**Table 2.** First eight cleaned TESS Sector 19 measurements of BL Cam ($N = 16{,}730$ rows total on GitHub). `BTJD` is $\mathrm{BJD}_{\mathrm{TDB}} - 2457000$, `Flux_e_s` is `PDCSAP_FLUX`, `Flux_Err_e_s` is its $1\sigma$ error, `Delta_T_mmag` is differential magnitude relative to the sector median ($1363.3\;\mathrm{e}^-\,\mathrm{s}^{-1}$, negative when brighter), and `Err_mmag` is the propagated $1\sigma$ uncertainty.

| `BTJD` (d) | `Flux_e_s` ($\mathrm{e}^-\,\mathrm{s}^{-1}$) | `Flux_Err_e_s` ($\mathrm{e}^-\,\mathrm{s}^{-1}$) | `Delta_T_mmag` (mmag) | `Err_mmag` (mmag) |
|---:|---:|---:|---:|---:|
| 1816.0887 | 1307.4 | 7.6 | $+45.4$ | 6.3 |
| 1816.0900 | 1326.8 | 7.6 | $+29.5$ | 6.2 |
| 1816.0914 | 1349.2 | 7.6 | $+11.2$ | 6.1 |
| 1816.0928 | 1395.8 | 7.7 | $-25.6$ | 6.0 |
| 1816.0942 | 1429.5 | 7.7 | $-51.5$ | 5.9 |
| 1816.0956 | 1494.4 | 7.8 | $-99.7$ | 5.7 |
| 1816.0970 | 1551.3 | 7.8 | $-140.3$ | 5.5 |
| 1816.0984 | 1584.3 | 7.9 | $-163.1$ | 5.4 |

---

## 4. Results

This section presents our measurements and statistical outputs without interpretation; physical discussion and literature comparisons appear in Section 5.

### 4.1 TAU 8-Inch CCD Photometry

<!-- Image file: fig8_tau_8in_photometry.png (renumbered as Fig. 1 in order of appearance) -->
Figure 1 displays the 2016 November 23 TAU 8-inch reduction ($N = 161$ frames, `BLCam-001.fits` to `BLCam-200.fits`, spanning $2.25\;\mathrm{hr}$). The raw sky-subtracted summed counts of comparison stars `C1`–`C3` brighten by $0.237\;\mathrm{mag}$ ($\sim 24\%$) as airmass drops from $1.553$ to $1.243$ ($\Delta X = -0.309$), corresponding to an effective atmospheric extinction slope of $k_{\mathrm{eff}} = 0.78\;\mathrm{mag\,airmass}^{-1}$. Dividing BL Cam by `C1 + C2 + C3` yields differential comparison residuals of $9.7\;\mathrm{mmag}$ (`C1`), $12.2\;\mathrm{mmag}$ (`C2`), and $10.5\;\mathrm{mmag}$ (`C3`) RMS. The resulting BL Cam differential light curve resolves $2.4$ asymmetric pulsation cycles with residual $\mathrm{RMS} = 35.7\;\mathrm{mmag}$ and $\chi^2_{\mathrm{red}} = 0.93$ (for $K = 3$), matching the median propagated error of $37.4\;\mathrm{mmag}$.

![TAU 8-inch CCD photometry of BL Cam on 2016-11-23 showing reference frame, rising raw counts vs airmass, differential light curve, and comparison star stability.](../outputs/figures/fig8_tau_8in_photometry.png)

**Figure 1.** TAU 8-inch CCD photometry of BL Cam on 2016 November 23 (`c1` clear filter, $N = 161$). *Top left:* reference frame 152 marking BL Cam (red circle) and comparison stars `C1`–`C3` (blue circles). *Top right:* raw sky-subtracted counts rising as airmass falls from $1.55$ to $1.24$. *Bottom left:* differential light curve ($\mathrm{RMS} = 35.7\;\mathrm{mmag}$) with the $K = 3$ Fourier curve and dotted line at the measured maximum ($\mathrm{BJD}_{\mathrm{TDB}} = 2457716.2734$). *Bottom right:* differential stability of `C1` ($9.7\;\mathrm{mmag}$), `C2` ($12.2\;\mathrm{mmag}$), and `C3` ($10.5\;\mathrm{mmag}$) versus airmass (solid gray line).

<!-- Image file: fig9_tau_8in_period_phase.png (renumbered as Fig. 2 in order of appearance) -->
Figure 2 shows the $q = 5$ Lomb–Scargle periodogram (Section 2.3) and phase-folded light curve, and Table 3 summarizes the weighted Fourier fits [Eqs. (8)–(9)] for $K = 1\text{--}4$. The periodogram peaks at $f_{\mathrm{LS}} = 26.60\;\mathrm{d}^{-1}$ ($P = 54.1\;\mathrm{min}$, power $0.804$, Rayleigh width $1/T = 10.67\;\mathrm{d}^{-1}$). The minimum-BIC and minimum-$\chi^2_{\mathrm{red}}$ model occurs at $K = 2$: $f_0 = 25.72 \pm 0.13\;\mathrm{d}^{-1}$, $P_{0,\mathrm{TAU}} = 55.98 \pm 0.29\;\mathrm{min}$ ($0.03888 \pm 0.00020\;\mathrm{d}$), $A_1 = 140.5\;\mathrm{mmag}$, $A_2 = 37.7\;\mathrm{mmag}$, model peak-to-peak amplitude $300.1\;\mathrm{mmag}$, and $\chi^2_{\mathrm{red}} = 0.923$. For $K = 3$ and $K = 4$, the higher-order amplitudes drop to $3.6$ and $5.2\;\mathrm{mmag}$ while $\chi^2_{\mathrm{red}}$ rises to $0.930$ and $0.931$ and BIC increases by $+9.3$ and $+17.8$. The refined time of maximum light in the sequence is $\mathrm{BJD}_{\mathrm{TDB}} = 2457716.2734$.

![TAU 8-inch Lomb-Scargle periodogram peaking at 26.60 d^-1 and phase-folded light curve overlaid with K = 3 Fourier fit.](../outputs/figures/fig9_tau_8in_period_phase.png)

**Figure 2.** *Left:* $q = 5$ Lomb–Scargle periodogram of the $2.25\;\mathrm{hr}$ TAU 8-inch light curve, peaking at $26.60\;\mathrm{d}^{-1}$ (dotted green) inside the broad $10.67\;\mathrm{d}^{-1}$ Rayleigh lobe around the TESS frequency $25.577\;\mathrm{d}^{-1}$ (dashed red). *Right:* two-cycle phase-folded differential curve covering $2.4$ cycles with the $K = 3$ Fourier model ($A_1 = 140.3\;\mathrm{mmag}$, solid red).

**Table 3.** Weighted nonlinear Fourier model selection for the TAU 8-inch clear-filter (`c1`) light curve ($N = 161$, 2016 November 23). Asterisk (\*) marks the minimum-BIC and minimum-$\chi^2_{\mathrm{red}}$ model ($K = 2$).

| $K$ | $\nu$ | $f_0$ ($\mathrm{d}^{-1}$) | $P_0$ (min) | $A_1$ (mmag) | $A_K$ (mmag) | PTP (mmag) | RMS (mmag) | $\chi^2_{\mathrm{red}}$ | BIC |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 157 | $25.61 \pm 0.20$ | $56.22 \pm 0.43$ | 138.8 | 138.8 | 277.6 | 45.2 | 1.499 | 255.7 |
| **2\*** | **155** | **$25.72 \pm 0.13$** | **$55.98 \pm 0.29$** | **140.5** | **37.7** | **300.1** | **35.8** | **0.923** | **173.6** |
| 3 | 153 | $25.73 \pm 0.13$ | $55.98 \pm 0.28$ | 140.3 | 3.6 | 296.7 | 35.7 | 0.930 | 182.9 |
| 4 | 151 | $25.72 \pm 0.13$ | $55.98 \pm 0.29$ | 141.1 | 5.2 | 308.6 | 35.5 | 0.931 | 191.4 |

### 4.2 TESS Light Curve, Periodogram, and Phase-Folded Waveform

<!-- Image file: fig1_bl_cam_lightcurve.png (renumbered as Fig. 3) -->
Figure 3 shows the cleaned TESS Sector 19 differential light curve of BL Cam ($N = 16{,}730$) and a 12-hour zoom of the opening cycles. The baseline spans $24.94\;\mathrm{d}$ with one $1.31\;\mathrm{d}$ downlink gap ($\mathrm{BTJD} = 1827.66\text{--}1828.97$). The raw RMS scatter is $69.7\;\mathrm{mmag}$, the 1st–99th percentile range is $221.1\;\mathrm{mmag}$, and the median single-cadence uncertainty is $6.15\;\mathrm{mmag}$ (correlated with $\Delta T$ at $r = 0.924$). In the 12-hour zoom, cycles rise more steeply than they decline and vary in maximum brightness from roughly $-165\;\mathrm{mmag}$ near $\mathrm{BTJD} = 1816.10$ to $-125\;\mathrm{mmag}$ near $1816.57$.

![BL Cam TESS Sector 19 light curve (top) and 12-hour zoom (bottom).](../outputs/figures/fig1_bl_cam_lightcurve.png)

**Figure 3.** Cleaned TESS Sector 19 `PDCSAP_FLUX` light curve of BL Cam ($N = 16{,}730$) in differential magnitude $\Delta T$ relative to the sector median (negative values are brighter). *Top:* full $24.94\;\mathrm{d}$ baseline with the $1.31\;\mathrm{d}$ downlink gap near $\mathrm{BTJD} = 1828$. *Bottom:* 12-hour zoom starting at $\mathrm{BTJD} = 1816.09$, showing individual asymmetric cycles and varying peak heights.

<!-- Image file: fig2_bl_cam_periodogram_phase.png (renumbered as Fig. 4) -->
Figure 4 presents the TESS Lomb–Scargle amplitude spectrum ($0.5\text{--}150\;\mathrm{d}^{-1}$, $q = 5$) and the phase-folded light curve. The highest peak falls at $f_{0,\mathrm{LS}} = 25.580\;\mathrm{d}^{-1}$ (normalized power $0.909$, analytical FAP zero in double precision), accompanied by peaks at $2f_0 \approx 51.16\;\mathrm{d}^{-1}$, $3f_0 \approx 76.73\;\mathrm{d}^{-1}$, a nearby peak at $f_3 \approx 25.25\;\mathrm{d}^{-1}$, and weaker peaks between $30$ and $55\;\mathrm{d}^{-1}$. Folding on the $K = 4$ nonlinear frequency $f_0 = 25.57748 \pm 0.00002\;\mathrm{d}^{-1}$ ($P_0 = 0.03909690 \pm 0.00000004\;\mathrm{d}$, or $56.2995 \pm 0.0001\;\mathrm{min}$; formal statistical error) yields a model peak-to-peak amplitude of $195.4\;\mathrm{mmag}$ and post-fit residual RMS of $10.45\;\mathrm{mmag}$, with increased scatter near maximum light ($\varphi = 0, 1$).

![Lomb-Scargle amplitude spectrum of BL Cam (left) and two-cycle phase-folded light curve with K = 4 Fourier fit and residuals (right).](../outputs/figures/fig2_bl_cam_periodogram_phase.png)

**Figure 4.** *Left:* Lomb–Scargle amplitude spectrum of BL Cam over $0.5\text{--}150\;\mathrm{d}^{-1}$ ($q = 5$), labeling $f_0$, $2f_0$, $3f_0$, and $f_3 = 25.25\;\mathrm{d}^{-1}$. *Right:* two-cycle phase-folded TESS curve ($\varphi = 0$ at maximum light) with the $K = 4$ Fourier fit ($A_1 = 94.9\;\mathrm{mmag}$, solid curve) and residuals below ($\mathrm{RMS} = 10.45\;\mathrm{mmag}$ vs. median error $6.15\;\mathrm{mmag}$).

### 4.3 Fourier Model Selection and $\chi^2(\omega)$ Scan

Table 4 reports the weighted nonlinear Fourier fits for $K = 1\text{--}8$ on TESS Sector 19, and Figure 5 plots $\chi^2_{\mathrm{red}}(K)$, residual RMS, and the rescaled $\Delta\chi^2_{\mathrm{scaled}}(\omega)$ scan [Eq. (10)]. Stepping from $K = 1$ to $K = 2$ reduces $\chi^2$ by $1.11 \times 10^5$ and RMS from $18.97$ to $10.82\;\mathrm{mmag}$. Adding $K = 3$ lowers $\Delta\mathrm{BIC}$ from $+3498$ to $+39.2$. At $K = 4$ (minimum raw BIC), $A_4 = 0.51 \pm 0.12\;\mathrm{mmag}$ ($4.4\sigma$), $\chi^2_{\mathrm{red}} = 3.074$, and $\mathrm{RMS} = 10.45\;\mathrm{mmag}$. For $K = 5$, $\Delta\mathrm{AIC} = -15.1$ while $\Delta\mathrm{BIC} = +0.4$; for $K = 6$ and $8$, $A_K \le 0.12\;\mathrm{mmag}$ ($\le 1.0\sigma$), $\chi^2_{\mathrm{red}}$ rises from $3.0732$ ($K = 5$) to $3.0738$ ($K = 8$), and $\Delta\mathrm{BIC}$ climbs to $+16.8$ and $+50.6$. Under rescaled BIC ($\chi^2 / 3.074$), $K = 3$ is favored over $K = 4$ by $\Delta\mathrm{BIC}_{\mathrm{scaled}} = +0.35$. Across all $K \ge 3$, $f_0$ is unchanged to six decimal places.

**Table 4.** Weighted nonlinear Fourier harmonic model selection for BL Cam (TESS Sector 19, $N = 16{,}730$; $p = 2K + 2$, $\nu = N - p$). At $K = 4$ (\*, minimum raw BIC), the harmonic amplitudes are $A_1 = 94.91 \pm 0.12$, $A_2 = 22.01 \pm 0.12$, $A_3 = 3.92 \pm 0.12$, and $A_4 = 0.51 \pm 0.12\;\mathrm{mmag}$.

| $K$ | $p$ | $\nu$ | $f_0$ ($\mathrm{d}^{-1}$) | $\chi^2$ | $\chi^2_{\mathrm{red}}$ | RMS (mmag) | $A_K$ (mmag) | $\Delta\mathrm{AIC}$ | $\Delta\mathrm{BIC}$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 4 | 16726 | $25.57742 \pm 0.00005$ | 166,086 | 9.930 | 18.97 | $96.29 \pm 0.21$ | $+114{,}692$ | $+114{,}631$ |
| 2 | 6 | 16724 | $25.57747 \pm 0.00002$ | 54,933 | 3.285 | 10.82 | $22.13 \pm 0.12$ | $+3544$ | $+3498$ |
| 3 | 8 | 16722 | $25.57748 \pm 0.00002$ | 51,456 | 3.077 | 10.46 | $3.92 \pm 0.12$ | $+69.8$ | $+39.2$ |
| **4\*** | **10** | **16720** | **$25.57748 \pm 0.00002$** | **51,397** | **3.074** | **10.45** | **$0.51 \pm 0.12$** | **$+15.1$** | **0.0** |
| 5 | 12 | 16718 | $25.57748 \pm 0.00002$ | 51,378 | 3.073 | 10.45 | $0.29 \pm 0.12$ | 0.0 | $+0.4$ |
| 6 | 14 | 16716 | $25.57748 \pm 0.00002$ | 51,375 | 3.073 | 10.45 | $0.12 \pm 0.12$ | $+1.0$ | $+16.8$ |
| 8 | 18 | 16712 | $25.57748 \pm 0.00002$ | 51,370 | 3.074 | 10.45 | $0.09 \pm 0.12$ | $+3.9$ | $+50.6$ |

In the right panel of Figure 5, the rescaled profile scan around $\omega_0 = 160.708\;\mathrm{rad\,d}^{-1}$ crosses $\Delta\chi^2_{\mathrm{scaled}} = +1$ at $-\Delta\omega = -1.47 \times 10^{-4}$ and $+\Delta\omega = +1.47 \times 10^{-4}\;\mathrm{rad\,d}^{-1}$ (asymmetry $< 0.01\%$), corresponding to a formal statistical half-width $\Delta f = 2.34 \times 10^{-5}\;\mathrm{d}^{-1}$ ($\Delta P = 5.1 \times 10^{-5}\;\mathrm{min}$). This matches the scaled nonlinear covariance estimate ($2.35 \times 10^{-5}\;\mathrm{d}^{-1}$) to $0.5\%$ and is $0.88$ times the single-sinusoid white-noise estimate from Eq. (11) ($2.66 \times 10^{-5}\;\mathrm{d}^{-1}$).

![Fourier model selection curve vs K (left) and rescaled Delta chi-squared scan around omega_0 (right).](../outputs/figures/fig3_bl_cam_fourier_chi2.png)

**Figure 5.** *Left:* reduced $\chi^2_{\mathrm{red}}$ (blue circles) and residual RMS (red squares) versus Fourier order $K$; the dashed line marks $K = 4$ and the inset zooms into $K \ge 3$. *Right:* rescaled $\Delta\chi^2_{\mathrm{scaled}}(\omega)$ scan at $K = 4$ with symmetric $\Delta\chi^2_{\mathrm{scaled}} = +1$ crossings at $\pm 1.47 \times 10^{-4}\;\mathrm{rad\,d}^{-1}$.

### 4.4 Multi-Mode Pre-Whitening

Simultaneous 10-mode pre-whitening over $5.0\text{--}150.0\;\mathrm{d}^{-1}$ reduces the TESS light-curve RMS from $69.7$ to $8.99\;\mathrm{mmag}$. Table 5 lists the leading six modes ($f_1\text{--}f_6$); all ten modes including phases and uncertainties appear in Appendix B (Table B1). Relative to the single-frequency $K = 4$ fit, simultaneous optimization shifts the dominant mode by $-0.00014\;\mathrm{d}^{-1}$ ($-6.1$ formal statistical $\sigma$) to $f_1 = 25.57733\;\mathrm{d}^{-1}$, while $f_2$ and $f_4$ sit $+0.0008$ and $+0.0014\;\mathrm{d}^{-1}$ from exact $2f_1$ and $3f_1$. The close peak $f_3 = 25.2529 \pm 0.0004\;\mathrm{d}^{-1}$ has ratio $f_3/f_1 = 0.9873$, and $f_6 = 50.8288\;\mathrm{d}^{-1}$ lies $0.0014\;\mathrm{d}^{-1}$ from $f_1 + f_3 = 50.8303\;\mathrm{d}^{-1}$. The strongest peak in the excluded $< 5.0\;\mathrm{d}^{-1}$ band remains at $1.584\;\mathrm{d}^{-1}$ before ($2.49\;\mathrm{mmag}$) and after ($2.26\;\mathrm{mmag}$) subtraction.

**Table 5.** Leading six modes from simultaneous 10-mode pre-whitening of BL Cam (TESS Sector 19, $5.0\text{--}150.0\;\mathrm{d}^{-1}$). Full 10-mode table appears in Appendix B.

| Mode | $f$ ($\mathrm{d}^{-1}$) | $\sigma_f^{\mathrm{MO99}}$ ($\mathrm{d}^{-1}$) | $P$ (min) | $A$ (mmag) | S/N | $\mathrm{RMS}_{\mathrm{after}}$ (mmag) | Classification |
|---|---:|---:|---:|---:|---:|---:|---|
| $f_1$ | 25.57733 | 0.00002 | 56.2999 | $94.99 \pm 0.10$ | 71.6 | 18.93 | Fundamental ($f_0$) |
| $f_2$ | 51.15550 | 0.00010 | 28.1495 | $22.11 \pm 0.10$ | 57.0 | 10.81 | Harmonic ($2f_0$) |
| $f_3$ | 25.2529 | 0.0004 | 57.0231 | $5.31 \pm 0.10$ | 20.0 | 10.14 | Independent |
| $f_4$ | 76.7334 | 0.0006 | 18.7663 | $3.89 \pm 0.10$ | 31.9 | 9.76 | Harmonic ($3f_0$) |
| $f_5$ | 46.3925 | 0.0007 | 31.0395 | $3.03 \pm 0.10$ | 18.3 | 9.53 | Independent |
| $f_6$ | 50.8288 | 0.0009 | 28.3304 | $2.49 \pm 0.10$ | 14.3 | 9.36 | Combination ($f_1 + f_3$) |

<!-- Image file: fig4_bl_cam_prewhitening.png (renumbered as Fig. 6) -->
Figure 6 compares the original and 10-mode residual spectra. The global median residual amplitude is $0.094\;\mathrm{mmag}$, while several peaks remain above the local $\mathrm{S/N} = 4$ curve, led by $44.13\;\mathrm{d}^{-1}$ ($1.34\;\mathrm{mmag}$, $\mathrm{S/N} = 13.6$) and a narrow peak near $4f_0 \approx 102.3\;\mathrm{d}^{-1}$ ($\sim 0.48\;\mathrm{mmag}$).

![Original TESS amplitude spectrum (top) and residual spectrum after 10-mode simultaneous subtraction with SNR = 4 curve (bottom).](../outputs/figures/fig4_bl_cam_prewhitening.png)

**Figure 6.** *Top:* original TESS Sector 19 amplitude spectrum ($5\text{--}150\;\mathrm{d}^{-1}$) with $f_1\text{--}f_6$ labeled. *Bottom:* residual spectrum after simultaneously subtracting 10 modes ($\mathrm{RMS} = 8.99\;\mathrm{mmag}$), with the local Breger et al. [@breger1993] $\mathrm{S/N} = 4$ threshold (dashed red curve).

### 4.5 $O - C$ Timing Residuals

<!-- Image file: fig6_bl_cam_oc_residuals.png (renumbered as Fig. 7) -->
From the TESS Sector 19 light curve we measure $597$ times of maximum light over $24.91\;\mathrm{d}$. Ordinary least squares yields the linear ephemeris

$$t_{\mathrm{calc}}(\mathrm{BTJD}) = (1816.10036 \pm 0.00005) + (0.03909669 \pm 0.00000012)\,E, \tag{17}$$

or $P_{\mathrm{lin}} = 56.2992 \pm 0.0002\;\mathrm{min}$. Figure 7 plots the $O - C$ residuals and their periodogram. Raw residuals span $-139$ to $+142\;\mathrm{s}$ ($\mathrm{RMS} = 48.9\;\mathrm{s}$). The $O - C$ Lomb–Scargle spectrum peaks at $f_{\mathrm{beat,LS}} = 0.323\;\mathrm{d}^{-1}$ (power $0.251$). A nonlinear sinusoid fit gives $f_{\mathrm{beat}} = 0.3215 \pm 0.0015\;\mathrm{d}^{-1}$, $P_{\mathrm{beat}} = 3.11 \pm 0.02\;\mathrm{d}$, and semi-amplitude $A_{\mathrm{beat}} = 34.7 \pm 2.5\;\mathrm{s}$, lowering the residual RMS to $42.3\;\mathrm{s}$ ($-13.5\%$). For comparison, the pre-whitening pair yields $f_1 - f_3 = 0.3244\;\mathrm{d}^{-1}$ ($P_{\mathrm{beat,pred}} = 3.08\;\mathrm{d}$) and Eq. (12) predicts $\Delta t_{\mathrm{max}} \approx 30.1\;\mathrm{s}$. A secondary peak appears near $4.79\;\mathrm{d}^{-1}$ (power $\sim 0.11$).

![O-C residuals for 597 TESS maxima with 3.11 d sinusoid (top) and its Lomb-Scargle periodogram (bottom).](../outputs/figures/fig6_bl_cam_oc_residuals.png)

**Figure 7.** *Top:* $O - C$ residuals of $597$ TESS Sector 19 maxima ($\mathrm{RMS} = 48.9\;\mathrm{s}$) with the fitted $3.11\;\mathrm{d}$ sinusoid ($A = 34.7\;\mathrm{s}$, solid red). *Bottom:* Lomb–Scargle periodogram of the $O - C$ series ($0.05\text{--}5.0\;\mathrm{d}^{-1}$), comparing the peak at $0.3215\;\mathrm{d}^{-1}$ (dashed red) with $f_1 - f_3 = 0.3244\;\mathrm{d}^{-1}$ (dotted green).

Connecting the single 2016 TAU maximum ($\mathrm{BJD}_{\mathrm{TDB}} = 2457716.2734$) to TESS Sector 19 ($\Delta t = 1099.83\;\mathrm{d}$) illustrates the cycle-count sensitivity: the difference between $P_{0,\mathrm{TESS}}$ and $P_{0,\mathrm{ZTF}}$ ($\Delta P = 1.01 \times 10^{-6}\;\mathrm{d}$, Section 4.6) accumulates to $2445\;\mathrm{s}$ ($0.72$ cycle) over $28{,}131$ cycles, and $P_{\mathrm{lin}} - P_{0,\mathrm{ZTF}}$ accumulates to $2949\;\mathrm{s}$ ($0.87$ cycle). Thus, extrapolating the single-sector TESS ephemeris backward leaves the integer cycle count $E$ ambiguous. Using the 7.27-year mean ZTF period instead gives $E_{\mathrm{ZTF}} = -28{,}130$ and a timing offset of $+253\;\mathrm{s}$ ($+0.07$ cycle; formal ZTF extrapolation $1\sigma = 6.3\;\mathrm{s}$).

### 4.6 ZTF $g$-Band Light Curve, Multiband Amplitudes, and Residual Sidebands

<!-- Image file: fig5_bl_cam_ztf.png (renumbered as Fig. 8) -->
Figure 8 shows the $7.27\;\mathrm{yr}$ ZTF $g$-band light curve ($N = 536$) and phase-folded $K = 3$ fit. The wide periodogram ($0.5\text{--}35.0\;\mathrm{d}^{-1}$) peaks at $f_{0,\mathrm{LS}} = 25.57680\;\mathrm{d}^{-1}$ (power $0.912$), flanked by $\pm 1\;\mathrm{d}^{-1}$ solar and sidereal daily aliases at $61\%\text{--}65\%$ of peak power (and $\pm 2\;\mathrm{d}^{-1}$ aliases at $10\%\text{--}16\%$; Table B2). The nonlinear $K = 3$ fit yields $f_{0,\mathrm{ZTF}} = 25.576819 \pm 0.000002\;\mathrm{d}^{-1}$ ($P_{0,\mathrm{ZTF}} = 0.039097903 \pm 0.000000003\;\mathrm{d}$, or $56.300981 \pm 0.000004\;\mathrm{min}$; formal statistical error), $\chi^2_{\mathrm{red}} = 3.45$, $\mathrm{RMS} = 23.2\;\mathrm{mmag}$, harmonic amplitudes $A_{g,1} = 166.6 \pm 1.4$, $A_{g,2} = 35.6$, and $A_{g,3} = 4.7\;\mathrm{mmag}$, and model peak-to-peak amplitude $337.7\;\mathrm{mmag}$.

![ZTF g-band light curve over 7.27 yr (left) and phase-folded curve with K = 3 Fourier fit (right).](../outputs/figures/fig5_bl_cam_ztf.png)

**Figure 8.** *Left:* cleaned ZTF $g$-band light curve of BL Cam ($N = 536$, median $13.37\;\mathrm{mag}$) spanning $7.27\;\mathrm{yr}$ ($t_0 = 2458313.0\;\mathrm{HJD}$). *Right:* two-cycle phase-folded curve at $f_{0,\mathrm{ZTF}} = 25.576819\;\mathrm{d}^{-1}$ with the $K = 3$ harmonic model ($A_{g,1} = 166.6\;\mathrm{mmag}$, solid red).

Across all three datasets, the fundamental frequency differs between TESS and ZTF by $f_{0,\mathrm{TESS}} - f_{0,\mathrm{ZTF}} = +0.00066\;\mathrm{d}^{-1}$ ($\Delta f / f_0 = 2.6 \times 10^{-5}$, corresponding to $v \approx 7.7\;\mathrm{km\,s}^{-1}$ in Doppler units), while the fundamental amplitudes decrease monotonically with wavelength: ZTF $g$ ($472\;\mathrm{nm}$, $166.6\;\mathrm{mmag}$, PTP $337.7\;\mathrm{mmag}$) $>$ TAU `c1` (clear optical, $140.5\;\mathrm{mmag}$ at $K = 2$, $140.3\;\mathrm{mmag}$ at $K = 3$, PTP $297\text{--}300\;\mathrm{mmag}$) $>$ TESS $T$ ($786.5\;\mathrm{nm}$, $94.9\;\mathrm{mmag}$, PTP $195.4\;\mathrm{mmag}$). The ZTF-to-TESS fundamental ratio is $A_{g,1}/A_{T,1} = 1.76 \pm 0.02$ (PTP ratio $1.73$), whereas Eq. (14) at $T_{\mathrm{eff}} = 7416\;\mathrm{K}$ yields $1.55$.

In the ZTF $K = 3$ residual Lomb–Scargle periodogram computed across the entire $0.5\text{--}35.0\;\mathrm{d}^{-1}$ band, the two strongest peaks appear symmetrically flanking $f_0$ at $f_0 - 0.00695\;\mathrm{d}^{-1}$ ($25.5699\;\mathrm{d}^{-1}$, power $0.238$) and $f_0 + 0.00695\;\mathrm{d}^{-1}$ ($25.5838\;\mathrm{d}^{-1}$, power $0.176$), well above the next-highest residual peak ($0.057$). The measured offset matches $1/144\;\mathrm{d} = 0.00694\;\mathrm{d}^{-1}$ within one frequency grid step ($P_{\mathrm{orb}} \approx 144\;\mathrm{d}$). From Eq. (13) with residual $\mathrm{RMS} = 23.2\;\mathrm{mmag}$ (average sideband amplitude $\sim 14.9\;\mathrm{mmag}$), $\alpha \approx 0.18\;\mathrm{rad}$, $\tau \approx 96\;\mathrm{s}$, and $K_1 \approx 15\;\mathrm{km\,s}^{-1}$.

### 4.7 Period–Luminosity Calibration Check and Distances vs. Gaia DR3

First, as a local calibration check, fitting Eq. (4) directly to the three TESS-measured stars using Gaia DR3 absolute magnitudes corrected with external dust maps ($M_{V,\mathrm{Gaia}} = 2.88$ for BL Cam, $2.68$ for SX Phe, and $2.74$ for CY Aqr) gives $M_V = -0.89\log_{10}(P\;\mathrm{[d]}) + 1.62$ across only $\Delta\log_{10} P = 0.19$. Table 6 therefore evaluates three published fundamental-mode calibrations: Cohen & Sarajedini [@cohen2012] (CS12: $M_V = (-3.389 \pm 0.090)\log_{10} P - (1.640 \pm 0.110)$), McNamara [@mcnamara1997] (Mc97: $M_V = -3.725\log_{10} P - 1.933$, adopting $\pm 0.15\;\mathrm{mag}$ scatter), and McNamara [@mcnamara2011] (Mc11: $M_V = (-2.89 \pm 0.13)\log_{10} P - (1.31 \pm 0.10)$). Apparent $V$ magnitudes are transformed from Gaia $G$ via Riello et al. [@riello2021] ($\sigma_{GV} = 0.030\;\mathrm{mag}$).

**Table 6.** Period–Luminosity distances from CS12, Mc97, and Mc11 compared with Gaia DR3 parallax distances before ($A_V = 0$) and after applying external dust-map extinction ($A_V = 1.09 \pm 0.04\;\mathrm{mag}$ from Bayestar2019 [@green2019] for BL Cam; $A_V = 0.22 \pm 0.02$ and $0.04 \pm 0.01\;\mathrm{mag}$ total line-of-sight Schlafly & Finkbeiner [@schlafly2011] values for CY Aqr and SX Phe). The TAU 8-inch period row uses $P_{0,\mathrm{TAU}} = 55.98 \pm 0.29\;\mathrm{min}$ with the Gaia-transformed $V = 13.13\;\mathrm{mag}$.

| Star (Period) | $b$ ($^\circ$) | $V$ (mag) | $A_V$ (mag) | $d_{\mathrm{Gaia}}$ (pc) | $d_{\mathrm{CS12}}$ (pc) ($\sigma$) | $d_{\mathrm{Mc97}}$ (pc) ($\sigma$) | $d_{\mathrm{Mc11}}$ (pc) ($\sigma$) |
|---|---:|---:|---:|---:|---:|---:|---:|
| BL Cam (TAU $P_0$) | $+6.9$ | 13.13 | 0.00 | $679 \pm 9$ | $994 \pm 78$ ($+4.0$) | $914 \pm 65$ ($+3.6$) | $1180 \pm 115$ ($+4.4$) |
| BL Cam (TAU $P_0$) | $+6.9$ | 13.13 | $1.09 \pm 0.04$ | $679 \pm 9$ | $603 \pm 49$ ($-1.5$) | $555 \pm 41$ ($-3.0$) | $716 \pm 71$ ($+0.5$) |
| BL Cam (TESS $P_0$) | $+6.9$ | 13.13 | 0.00 | $679 \pm 9$ | $998 \pm 78$ ($+4.0$) | $918 \pm 65$ ($+3.7$) | $1184 \pm 115$ ($+4.4$) |
| BL Cam (TESS $P_0$) | $+6.9$ | 13.13 | $1.09 \pm 0.04$ | $679 \pm 9$ | $605 \pm 49$ ($-1.5$) | $557 \pm 41$ ($-2.9$) | $719 \pm 71$ ($+0.6$) |
| CY Aqr (TESS $P_0$) | $-46.9$ | 11.07 | 0.00 | $419 \pm 3$ | $524 \pm 38$ ($+2.7$) | $497 \pm 35$ ($+2.2$) | $595 \pm 52$ ($+3.4$) |
| CY Aqr (TESS $P_0$) | $-46.9$ | 11.07 | $0.22 \pm 0.02$ | $419 \pm 3$ | $474 \pm 35$ ($+1.6$) | $449 \pm 32$ ($+0.9$) | $538 \pm 47$ ($+2.5$) |
| SX Phe (TESS $P_0$) | $-70.4$ | 7.31 | 0.00 | $83.0 \pm 0.1$ | $86 \pm 6$ ($+0.5$) | $81 \pm 6$ ($-0.3$) | $99 \pm 9$ ($+1.8$) |
| SX Phe (TESS $P_0$) | $-70.4$ | 7.31 | $0.04 \pm 0.01$ | $83.0 \pm 0.1$ | $85 \pm 6$ ($+0.3$) | $80 \pm 6$ ($-0.6$) | $97 \pm 9$ ($+1.6$) |

For reference, the total Galactic line-of-sight Schlafly & Finkbeiner [@schlafly2011] reddening toward BL Cam is $E(B-V)_\infty = 0.568\;\mathrm{mag}$ ($A_{V,\infty} = 1.76\;\mathrm{mag}$). Propagating the $0.52\%$ uncertainty in $P_{0,\mathrm{TAU}}$ contributes $0.008\;\mathrm{mag}$ to $M_V$, yielding TAU-based distances within $0.4\%$ of the TESS-based values.

### 4.8 Derived Physical Parameters of BL Cam

Table 7 lists the stellar parameters derived from Eqs. (15)–(16) using $P_{0,\mathrm{TESS}}$, $BC_V = 0.03 \pm 0.02\;\mathrm{mag}$, $Q = 0.0325 \pm 0.0015\;\mathrm{d}$, and Gaia DR3 GSP-Phot values $T_{\mathrm{eff}} = 7416 \pm 100\;\mathrm{K}$ and $\log g = 4.20 \pm 0.10\;\mathrm{dex}$ (nominal systematic error floors).

**Table 7.** Derived physical parameters of BL Cam from CS12 alongside cross-checks using Mc97, Mc11, TIC v8, and Gaia DR3 $\log g$.

| Parameter | CS12 + Pulsation / Gaia | Cross-Check |
|---|---|---|
| $M_{\mathrm{bol}}$ (mag) | $3.16 \pm 0.17$ | $3.34$ (Mc97); $2.79$ (Mc11) |
| $L$ ($L_\odot$) | $4.28 \pm 0.67$ | $3.63$ (Mc97); $6.03$ (Mc11) |
| $R$ ($R_\odot$) | $1.25 \pm 0.10$ | $1.15$ (Mc97); $1.49$ (Mc11); $1.14$ (TIC v8) |
| $\bar{\rho}_{\mathrm{puls}}$ ($\bar{\rho}_\odot$) | $0.69 \pm 0.06$ ($0.97\;\mathrm{g\,cm}^{-3}$) | $0.46 \pm 0.11$ ($\log g$; $1.8\sigma$ diff.) |
| $M_{\star,\mathrm{puls}}$ ($M_\odot$) | $1.36 \pm 0.36$ | $1.06$ (Mc97); $2.28$ (Mc11); $0.91 \pm 0.26$ ($\log g$; $1.0\sigma$ diff.) |

### 4.9 Comparison with SX Phe, CY Aqr, and the Gaia Sample

<!-- Image file: fig7_comparison_stars.png (renumbered as Fig. 9) -->
Figure 9 compares the phase-folded TESS curves of BL Cam, SX Phe, and CY Aqr (top row), plots all six catalog stars on an uncorrected Gaia DR3 H–R diagram (bottom left), and illustrates the BL Cam distance comparison (bottom right). Table 8 lists the homogeneous TESS $K = 4$ fit parameters.

![Comparison of phase-folded TESS light curves for BL Cam, SX Phe, and CY Aqr (top), Gaia DR3 H-R diagram for 6 stars (bottom left), and BL Cam distance comparison (bottom right).](../outputs/figures/fig7_comparison_stars.png)

**Figure 9.** *Top:* two-cycle phase-folded TESS light curves with $K = 4$ Fourier fits (solid red) for BL Cam (left), SX Phe (middle), and CY Aqr (right). *Bottom left:* uncorrected Gaia DR3 H–R diagram ($M_G$ vs. $T_{\mathrm{eff}}$) for all six stars; the dashed arrow indicates BL Cam's upward shift for $A_V = 0.74\;\mathrm{mag}$ (note: the updated Bayestar2019 value $A_V = 1.09\;\mathrm{mag}$ shifts $M_G$ further upward to $\approx 2.99$). *Bottom right:* BL Cam distance comparison generated from the previous empirical-reddening pipeline run ($A_V = 0.74\;\mathrm{mag}$); updated external dust-map values appear in Table 6.

**Table 8.** Homogeneous TESS 2-minute `PDCSAP_FLUX` and $K = 4$ Fourier fit comparison for BL Cam, SX Phe, and CY Aqr.

| Star | Sector | $N$ | Baseline (d) | `CROWDSAP` | $f_0$ ($\mathrm{d}^{-1}$) | $P_0$ (min) | $A_1$ (mmag) | PTP (mmag) | $\chi^2_{\mathrm{red}}$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BL Cam | 19 | 16,730 | 24.94 | 0.856 | $25.57748 \pm 0.00002$ | $56.300 \pm 0.0001$ | $94.9 \pm 0.1$ | 195.4 | 3.07 |
| SX Phe | 2 | 18,283 | 27.41 | 0.9996 | $18.19355 \pm 0.00004$ | $79.149 \pm 0.0002$ | $141.8 \pm 0.4$ | 312.8 | 19,987 |
| CY Aqr | 42 | 9,603 | 22.82 | 0.998 | $16.38312 \pm 0.00001$ | $87.895 \pm 0.0001$ | $196.2 \pm 0.2$ | 475.0 | 75.8 |

BL Cam's pulsation period is $28.9\%$ shorter than SX Phe's (frequency $40.6\%$ higher) and $35.9\%$ shorter than CY Aqr's (frequency $56.1\%$ higher). In Gaia DR3 (Appendix A), BL Cam exhibits $\log g = 4.20\;\mathrm{dex}$ (versus $3.97$ for SX Phe and $3.98$ for CY Aqr), the lowest metallicity in the sample ($[\mathrm{M/H}] = -2.16$), and the highest `RUWE` ($1.551$, compared with $0.94\text{--}1.02$ for SX Phe, CY Aqr, XX Cyg, and AI Vel, and $1.36$ for DY Peg).

---

## 5. Conclusions

Combining dedicated TAU 8-inch campus CCD photometry with archival TESS, ZTF, Gaia DR3, and dust-map data tests BL Cam's pulsation properties, binarity, distance, and bulk structure across complementary observational regimes.

**TAU 8-Inch Ground-Based Measurement and Multiband Amplitudes.** Our 2016 November 23 TAU run demonstrates that even a $2.25\;\mathrm{hr}$ clear-filter sequence on a $203\;\mathrm{mm}$ rooftop telescope detects BL Cam's asymmetric $56\;\mathrm{min}$ oscillation ($P_0 = 55.98 \pm 0.29\;\mathrm{min}$, consistent within $1.1\sigma$ of TESS) and yields essentially the same CS12 P–L distance as TESS ($603 \pm 49\;\mathrm{pc}$ vs. $605 \pm 49\;\mathrm{pc}$ at $A_V = 1.09\;\mathrm{mag}$) because the $0.5\%$ period error contributes only $0.008\;\mathrm{mag}$ to $M_V$. The clear-filter amplitude ($140.5\;\mathrm{mmag}$; PTP $300\;\mathrm{mmag}$) sits squarely between ZTF $g$ ($166.6\;\mathrm{mmag}$) and TESS $T$ ($94.9\;\mathrm{mmag}$), matching the expected monotonic decline with wavelength for temperature-dominated pulsation and aligning with the historical $300\text{--}350\;\mathrm{mmag}$ visual range [@berg1977; @alvarez2011_3070]. Note, however, that the broad $10.7\;\mathrm{d}^{-1}$ Rayleigh lobe limits independent peak finding (the LS peak sits at $26.60\;\mathrm{d}^{-1}$), the formal $\pm 0.29\;\mathrm{min}$ error is likely optimistic over only $2.4$ correlated cycles, and the unusually steep extinction slope ($k_{\mathrm{eff}} = 0.78\;\mathrm{mag\,airmass}^{-1}$, 2–3$\times$ typical clear-sky values) indicates thin clouds, haze, or dew during the run.

**TESS Pulsation Spectrum, Systematic Errors, and Beat Wave.** TESS Sector 19 isolates BL Cam's fundamental radial mode alongside a rich secondary spectrum, reducing the residual RMS from $69.7$ to $8.99\;\mathrm{mmag}$ after 10-mode pre-whitening. Importantly, while the $\Delta\chi^2_{\mathrm{scaled}} = +1$ scan confirms parabolic symmetry around the single-mode minimum ($\pm 2.34 \times 10^{-5}\;\mathrm{d}^{-1}$), adding secondary modes shifts $f_1$ by $-6.1\sigma$ due to spectral-window leakage over the finite $24.9\;\mathrm{d}$ baseline, and TESS differs from ZTF by $\sim 28\sigma$. Thus, the formal statistical error substantially underestimates the true systematic frequency uncertainty. The independent mode $f_3 = 25.2529 \pm 0.0004\;\mathrm{d}^{-1}$ ($f_3/f_1 = 0.9873$) is far too close to $f_1$ to be a radial overtone and matches the dipole non-radial mode identified by Szewczuk et al. [@szewczuk2026_9076], while sitting in $2.9\sigma$ tension with the ground-based measurement of $25.247 \pm 0.002\;\mathrm{d}^{-1}$ by Zong et al. [@zong2019_2557]. The genuine combination $f_6 \approx f_1 + f_3$ confirms nonlinear coupling, and multiple remaining peaks above $\mathrm{S/N} = 4$ [@breger1993] show that BL Cam excites more than 10 modes. In the timing domain, the $3.11 \pm 0.02\;\mathrm{d}$, $34.7 \pm 2.5\;\mathrm{s}$ oscillation in the TESS $O - C$ diagram agrees closely with the beat frequency $f_1 - f_3 = 0.3244\;\mathrm{d}^{-1}$ ($3.08\;\mathrm{d}$) and predicted timing shift ($30.1\;\mathrm{s}$), showing that mode interference drives the short-term timing scatter.

**ZTF Orbital Sidebands, Amplitude Ratio, and Epoch Linking.** Despite sparse nightly sampling and strong $\pm 1\;\mathrm{d}^{-1}$ aliases, the 7.27-year ZTF $g$-band light curve [@bellm2019] displays two symmetric residual peaks at $f_0 \pm 0.00695\;\mathrm{d}^{-1}$ that are the two strongest signals across the entire $0.5\text{--}35\;\mathrm{d}^{-1}$ residual spectrum (powers $0.238$ and $0.176$ vs. $0.057$ for the next peak). Rather than relying on a narrow-window FAP, this global dominance confirms the $\sim 144\;\mathrm{d}$ binary orbit reported by Fauvaud et al. [@fauvaud2010_2748] and Szewczuk et al. [@szewczuk2026_9076]—echoed by BL Cam's elevated Gaia DR3 `RUWE = 1.551` [@lindegren2021]. The inferred orbital semi-amplitude $K_1 \approx 15\;\mathrm{km\,s}^{-1}$ ($\tau \approx 96\;\mathrm{s}$) is physically compatible with the smaller phase-dependent Doppler shift ($v \approx 7.7\;\mathrm{km\,s}^{-1}$) implied by $f_{0,\mathrm{TESS}} - f_{0,\mathrm{ZTF}}$ across the $17\%$ of an orbit sampled by Sector 19. Because that offset accumulates to $0.72\text{--}0.87$ cycle over $3.01\;\mathrm{yr}$, single-sector TESS extrapolation cannot uniquely phase-connect the 2016 TAU maximum to 2019; even using the 7-year mean ZTF period, the $+253\;\mathrm{s}$ residual mixes orbital LTT ($\pm 96\;\mathrm{s}$), mode beating ($\pm 35\;\mathrm{s}$), clock-scale offsets ($\sim 69\;\mathrm{s}$), and possible secular period evolution [@fauvaud2010_2748; @zong2019_2557; @abdelsabour2022_5080]. Finally, the observed ZTF-to-TESS amplitude ratio ($1.76 \pm 0.02$) exceeds the pure Planck ratio ($1.55$) by $+13\%$; because `PDCSAP_FLUX` already corrects for catalog dilution via `CROWDSAP`, this excess likely reflects stellar-atmosphere effects (limb darkening and hydrogen-continuum opacity) together with any residual uncertainty in the crowding correction.

**P–L Distance, External Extinction, and Stellar Parameters.** Fitting a local P–L relation to only three stars spanning $\Delta\log_{10} P = 0.19$ yields an unphysically shallow slope ($-0.89$), demonstrating why external calibrations [@mcnamara1997; @mcnamara2011; @cohen2012] are essential. Using independent dust maps eliminates circular color-excess estimates: Bayestar2019 [@green2019] gives $A_V = 1.09 \pm 0.04\;\mathrm{mag}$ for low-latitude BL Cam (below the total Galactic column $A_{V,\infty} = 1.76\;\mathrm{mag}$ from Schlafly & Finkbeiner [@schlafly2011], consistent with BL Cam sitting $z \approx +82\;\mathrm{pc}$ above the plane), bringing CS12 ($605 \pm 49\;\mathrm{pc}$, $-1.5\sigma$) and Mc11 ($719 \pm 71\;\mathrm{pc}$, $+0.6\sigma$) close to Gaia DR3 ($679 \pm 9\;\mathrm{pc}$ [@gaia2023; @riello2021]), while Mc97 falls slightly below ($557 \pm 41\;\mathrm{pc}$, $-2.9\sigma$). Note that `RUWE = 1.551` suggests slight astrometric perturbation from the binary companion may also affect Gaia's single-star parallax [@lindegren2021]. For the comparison stars, Schlafly & Finkbeiner [@schlafly2011] dust values confirm negligible reddening for SX Phe ($A_V = 0.04\;\mathrm{mag}$) and modest reddening for CY Aqr ($A_V = 0.22\;\mathrm{mag}$), bringing both CS12 and Mc97 within $0.3\text{--}1.6\sigma$ of Gaia. Physically, the CS12- and Mc97-based mass estimates ($1.36 \pm 0.36$ and $1.06\;M_\odot$) and surface-gravity cross-check ($0.91 \pm 0.26\;M_\odot$, where $\bar{\rho} \propto g/R$ accounts for the $1.8\sigma$ density difference) lie above the $\sim 0.8\;M_\odot$ turnoff of an old metal-poor halo star ($[\mathrm{Fe/H}] = -2.4 \pm 0.2\;\mathrm{dex}$ [@mcnamara1997]; Gaia GSP-Phot $[\mathrm{M/H}] = -2.16\;\mathrm{dex}$, which carries larger systematics for hot metal-poor stars). This supports a blue-straggler / binary mass-transfer origin [@cohen2012; @szewczuk2026_9076]. Conversely, Mc11 (calibrated largely on higher-metallicity HADS stars) overpredicts BL Cam's luminosity and mass ($2.28\;M_\odot$) without a metallicity term. Across the comparison trio, BL Cam's smaller radius and higher surface gravity explain why its period is $28.9\%$ shorter than SX Phe [@antoci2019_2018] and $35.9\%$ shorter than CY Aqr [@lian2025_4189], situating it at the compact, metal-poor end of the lower instability strip alongside DY Peg, XX Cyg [@niu2023_9477], and AI Vel [@walczak2026_4796; @ziaali2025_6780].

**Limitations and Future Work.** Five concrete improvements would strengthen a follow-up study: (1) re-aligning all $348$ TAU 8-inch frames to a single reference image (instead of $50$-frame batches) to recover the $137$ border-clipped exposures, nearly doubling the local baseline to $\sim 4\;\mathrm{hr}$ and halving $\sigma_{P,\mathrm{TAU}}$; (2) cross-matching `C1`–`C3` in APASS/Gaia to construct a calibrated apparent-magnitude light curve $m_T(t)$ directly from the TAU telescope; (3) obtaining multi-filter photometry (`B, V, R` locally and ZTF `r`-band) to measure amplitude ratios and phase lags ($\Delta\phi$) for formal mode identification ($l, m$); (4) retrieving Gaia DR3 GSP-Phot extinction (`ag_gspphot`) and additional TESS sectors (or QLP/FFI photometry) alongside `BJD_TDB`-standardized multi-year timing and pre-whitening beyond 10 modes with Monte Carlo uncertainties; and (5) acquiring high-resolution, phase-resolved spectroscopy to measure BL Cam's radial-velocity orbit and refine $T_{\mathrm{eff}}$, $\log g$, and $[\mathrm{Fe/H}]$.

---

## Acknowledgments

This paper includes data collected by the TESS mission, obtained from the Mikulski Archive for Space Telescopes (MAST) at the Space Telescope Science Institute, funded by the NASA Science Mission Directorate. It also uses observations from the Zwicky Transient Facility (ZTF) project at Palomar Observatory (NSF Grant No. AST-2034437), served via NASA/IPAC Infrared Science Archive (IRSA), and data from the European Space Agency (ESA) mission *Gaia* (`https://www.cosmos.esa.int/gaia`), processed by DPAC. We thank the Tel Aviv University Observatory staff for the 2016 November 23 CCD sequence. This analysis relies on `NumPy` [@harris2020], `SciPy` [@virtanen2020], `Astropy` [@astropy2022], and `Matplotlib` [@hunter2007].

---

## References

1. Abdel-Sabour, M., Nouh, M. I., Shokry, A., et al. (2022). Photometric and Spectroscopic Analysis of the SX Phe Star BL Cam. *Astrophysics*, 65, 456–469. [@abdelsabour2022_5080]
2. Alvarez, M., Michel, R., Fox-Machado, L., et al. (2011). Spectroscopy of BL Cam – Observations. *RevMexAA(SC)*, `arXiv:1103.3070`. [@alvarez2011_3070]
3. Antoci, V., Cunha, M. S., Bowman, D. M., et al. (2019). The first view of $\delta$ Scuti and $\gamma$ Doradus stars with the TESS mission. *MNRAS*, 490, 4040–4059. [@antoci2019_2018]
4. Astropy Collaboration, Price-Whelan, A. M., Lim, P. L., et al. (2022). The Astropy Project (v5.0). *ApJ*, 935, 167. [@astropy2022]
5. Bellm, E. C., Kulkarni, S. R., Graham, M. J., et al. (2019). The Zwicky Transient Facility: System Overview, Performance, and First Results. *PASP*, 131, 018002. [@bellm2019]
6. Berg, R. A., & Duthie, J. G. (1977). GD 428: an Extreme Dwarf Cepheid. *ApJ*, 215, L25. [@berg1977]
7. Breger, M., Stich, J., Garrido, R., et al. (1993). Nonradial pulsation of the delta Scuti star BU Cancri in the Praesepe cluster. *A&A*, 271, 482–486. [@breger1993]
8. Breger, M., & Pamyatnykh, A. (1998). Period Changes of Delta Scuti Stars and Stellar Evolution. *Comm. Asteroseismology*, 100. [@breger1998_2076]
9. Breger, M., Lenz, P., & Pamyatnykh, A. A. (2008). Regularities in the frequency spacings of Delta Scuti stars and the s–f Diagram. *Comm. Asteroseismology*, 157, 56–61. [@breger2008_5644]
10. Breger, M., Lenz, P., & Pamyatnykh, A. A. (2009). Toward mode selection in Delta Scuti stars: Regularities in observed and theoretical frequency spectra. *MNRAS*, 396, 291–298. [@breger2008_0856]
11. Cohen, R. E., & Sarajedini, A. (2012). SX Phoenicis period–luminosity relations and the blue straggler connection. *MNRAS*, 419, 342–357. [@cohen2012]
12. Fauvaud, S., Sareyan, J.-P., Ribas, I., et al. (2010). The field high-amplitude SX Phe variable BL Cam. II. Evidence of a binary – possibly triple – system. *A&A*, 515, A39. [@fauvaud2010_2748]
13. Gaia Collaboration, Vallenari, A., Brown, A. G. A., et al. (2023). Gaia Data Release 3: Summary of the content and survey properties. *A&A*, 674, A1. [@gaia2023]
14. Green, G. M., Schlafly, E. F., Zucker, C., Speagle, J. S., & Finkbeiner, D. P. (2019). A 3D Dust Map Based on Gaia, Pan-STARRS 1, and 2MASS. *ApJ*, 887, 93. [@green2019]
15. Harris, C. R., Millman, K. J., van der Walt, S. J., et al. (2020). Array programming with NumPy. *Nature*, 585, 357–362. [@harris2020]
16. Hunter, J. D. (2007). Matplotlib: A 2D Graphics Environment. *Comput. Sci. Eng.*, 9, 90–95. [@hunter2007]
17. Lian, M., Niu, J.-S., & Xue, H.-F. (2025). CY Aquarii: A Triple System with Twin Companions. *ApJ*, 983, 140. [@lian2025_4189]
18. Lindegren, L., Klioner, S. A., Hernández, J., et al. (2021). Gaia Early Data Release 3: The astrometric solution. *A&A*, 649, A2. [@lindegren2021]
19. Lomb, N. R. (1976). Least-squares frequency analysis of unequally spaced data. *Ap&SS*, 39, 447–462. [@lomb1976]
20. Mamajek, E. E., Prsa, A., Torres, G., et al. (2015). IAU 2015 Resolution B3 on Recommended Nominal Conversion Constants. `arXiv:1510.07674`. [@mamajek2015]
21. McNamara, D. H. (1997). Luminosities of SX Phoenicis, Large-Amplitude Delta Scuti, and RR Lyrae Stars. *PASP*, 109, 1221–1232. [@mcnamara1997]
22. McNamara, D. H. (2011). Delta Scuti, SX Phoenicis, and RR Lyrae Stars in Galaxies and Globular Clusters. *AJ*, 142, 110. [@mcnamara2011]
23. Montgomery, M. H., & O'Donoghue, D. (1999). A derivation of the errors for least squares fitting to time series data. *Delta Scuti Star Newsletter*, 13, 28. [@montgomery1999]
24. Niu, J.-S., Liu, Y., & Xue, H.-F. (2023). Uncorrelated Amplitude and Frequency Variations of the Harmonics in SX Phoenicis Star XX Cygni. *AJ*, 166, 43. [@niu2023_9477]
25. Ricker, G. R., Winn, J. N., Vanderspek, R., et al. (2015). Transiting Exoplanet Survey Satellite. *J. Astron. Telesc. Instrum. Syst.*, 1, 014003. [@ricker2015]
26. Riello, M., De Angeli, F., Evans, D. W., et al. (2021). Gaia Early Data Release 3: Photometric content and validation. *A&A*, 649, A3. [@riello2021]
27. Scargle, J. D. (1982). Studies in astronomical time series analysis. II. *ApJ*, 263, 835–853. [@scargle1982]
28. Schlafly, E. F., & Finkbeiner, D. P. (2011). Measuring Reddening with Sloan Digital Sky Survey Stellar Spectra and Recalibrating SFD. *ApJ*, 737, 103. [@schlafly2011]
29. Szewczuk, W., Daszyńska-Daszkiewicz, J., Walczak, P., & Rodríguez, E. (2026). Asteroseismology of the multiperiodic field SX Phe pulsator BL Camelopardalis. *A&A*, 714, A170. [@szewczuk2026_9076]
30. VanderPlas, J. T. (2018). Understanding the Lomb–Scargle Periodogram. *ApJS*, 236, 16. [@vanderplas2018]
31. Virtanen, P., Gommers, R., Oliphant, T. E., et al. (2020). SciPy 1.0: fundamental algorithms for scientific computing in Python. *Nature Methods*, 17, 261–272. [@virtanen2020]
32. Walczak, P., Daszyńska-Daszkiewicz, J., Niewiadomski, W., & Szewczuk, W. (2026). Asteroseismology of AI Velorum. *A&A*, online ahead of print. [@walczak2026_4796]
33. Wang, S., & Chen, X. (2019). The Optical to Mid-infrared Extinction Law. *ApJ*, 877, 116. [@wang2019]
34. Ziaali, E., de Franciscis, S., Pascual-Granado, J., et al. (2025). A complex network approach to TESS light curves of $\delta$ Sct stars. *A&A*, 702, A99. [@ziaali2025_6780]
35. Zong, P., Esamdin, A., Fu, J. N., et al. (2019). Pulsations of the SX Phe Star BL Camelopardalis. *PASP*, 131, 064202. [@zong2019_2557]

---

## Appendix

### Appendix A: Six-Star Gaia DR3 and TIC v8 Catalog Table

**Table A1.** Gaia DR3 astrometry, photometry, GSP-Phot parameters, and TIC v8 contamination ratios for all six targets. Absolute magnitudes $M_G$ are uncorrected for extinction.

| Star | TIC ID | $l, b$ ($^\circ$) | $p$ (mas) | $d_{\mathrm{Gaia}}$ (pc) | $G$ (mag) | $G_{\mathrm{BP}}-G_{\mathrm{RP}}$ | $M_G$ | $T_{\mathrm{eff}}$ (K) | $\log g$ | $[\mathrm{M/H}]$ | `RUWE` | RV ($\mathrm{km\,s}^{-1}$) | `contratio` |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BL Cam | 392774261 | 141.2, $+6.9$ | $1.47 \pm 0.02$ | $679 \pm 9$ | 13.02 | 0.67 | 3.86 | 7416 | 4.20 | $-2.16$ | 1.55 | — | 0.128 |
| SX Phe | 224285325 | 341.4, $-70.4$ | $12.05 \pm 0.02$ | $83.0 \pm 0.1$ | 7.26 | 0.36 | 2.66 | 7165 | 3.97 | $-2.09$ | 0.97 | $-26 \pm 5$ | 0.0004 |
| CY Aqr | 422412568 | 69.2, $-46.9$ | $2.39 \pm 0.02$ | $419 \pm 3$ | 11.00 | 0.50 | 2.89 | 7153 | 3.98 | $-1.97$ | 0.97 | $-27 \pm 10$ | 0.004 |
| DY Peg | 218046347 | 90.7, $-39.2$ | $2.46 \pm 0.05$ | $407 \pm 7$ | 10.33 | 0.46 | 2.28 | 7207 | 3.96 | $-1.12$ | 1.36 | $-27 \pm 4$ | 0.012 |
| XX Cyg | 233310793 | 92.5, $+14.4$ | $0.86 \pm 0.02$ | $1163 \pm 23$ | 11.85 | 0.50 | 1.53 | 7076 | 3.70 | $-0.56$ | 1.02 | $-101 \pm 4$ | 0.176 |
| AI Vel | 81709032 | 260.9, $-5.5$ | $9.97 \pm 0.02$ | $100.3 \pm 0.2$ | 6.52 | 0.42 | 1.51 | 7188 | 3.67 | $-1.33$ | 0.94 | $+17 \pm 3$ | 0.028 |

### Appendix B: Complete 10-Mode Pre-Whitening and ZTF Diagnostics

**Table B1.** Complete 10-mode simultaneous pre-whitening solution for BL Cam (TESS Sector 19, final $\mathrm{RMS} = 8.99\;\mathrm{mmag}$, phases relative to $t_0 = 1816.089\;\mathrm{BTJD}$).

| Mode | $f$ ($\mathrm{d}^{-1}$) | $\sigma_f^{\mathrm{MO99}}$ | $\sigma_f^{\mathrm{NLLS}}$ | $P$ (d) | $A$ (mmag) | $\phi_0$ (rad) | Noise (mmag) | S/N | $\mathrm{RMS}_{\mathrm{after}}$ | Class |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| $f_1$ | 25.57733 | 0.00002 | 0.00002 | 0.03910 | $94.99 \pm 0.10$ | $+2.69 \pm 0.001$ | 1.31 | 71.6 | 18.93 | Fundamental ($f_0$) |
| $f_2$ | 51.15550 | 0.00010 | 0.00010 | 0.01955 | $22.11 \pm 0.10$ | $+1.14 \pm 0.004$ | 0.38 | 57.0 | 10.81 | Harmonic ($2f_0$) |
| $f_3$ | 25.2529 | 0.0004 | 0.0004 | 0.03960 | $5.31 \pm 0.10$ | $+2.52 \pm 0.02$ | 0.26 | 20.0 | 10.14 | Independent |
| $f_4$ | 76.7334 | 0.0006 | 0.0006 | 0.01303 | $3.89 \pm 0.10$ | $+0.13 \pm 0.03$ | 0.12 | 31.9 | 9.76 | Harmonic ($3f_0$) |
| $f_5$ | 46.3925 | 0.0007 | 0.0007 | 0.02156 | $3.03 \pm 0.10$ | $-0.39 \pm 0.03$ | 0.16 | 18.3 | 9.53 | Independent |
| $f_6$ | 50.8288 | 0.0009 | 0.0009 | 0.01967 | $2.49 \pm 0.10$ | $+1.31 \pm 0.04$ | 0.17 | 14.3 | 9.36 | Combination ($f_1+f_3$) |
| $f_7$ | 51.3955 | 0.0010 | 0.0010 | 0.01946 | $2.17 \pm 0.10$ | $+0.80 \pm 0.05$ | 0.16 | 13.5 | 9.24 | Independent |
| $f_8$ | 53.861 | 0.001 | 0.001 | 0.01857 | $1.83 \pm 0.10$ | $+1.72 \pm 0.05$ | 0.13 | 14.4 | 9.15 | Independent |
| $f_9$ | 47.883 | 0.001 | 0.001 | 0.02088 | $1.85 \pm 0.10$ | $+0.79 \pm 0.05$ | 0.14 | 12.8 | 9.05 | Independent |
| $f_{10}$ | 32.547 | 0.002 | 0.001 | 0.03072 | $1.49 \pm 0.10$ | $-1.12 \pm 0.07$ | 0.15 | 9.9 | 8.99 | Independent |

**Table B2.** ZTF $g$-band daily aliases (relative to $25.57680\;\mathrm{d}^{-1}$, power $0.912$) and the two strongest residual peaks in $0.5\text{--}35.0\;\mathrm{d}^{-1}$ around $f_{0,\mathrm{ZTF}} = 25.576819\;\mathrm{d}^{-1}$ (next-highest residual peak: power $0.057$).

| Feature | Frequency ($\mathrm{d}^{-1}$) | Offset ($\mathrm{d}^{-1}$) | LS Power | Ratio / Note | Implied $P_{\mathrm{orb}}$ (d) |
|---|---:|---:|---:|---|---:|
| $k=-2$ sidereal alias | 23.571 | $-2.005$ | 0.144 | 15.8% of peak | — |
| $k=-2$ solar alias | 23.577 | $-2.000$ | 0.093 | 10.2% of peak | — |
| $k=-1$ sidereal alias | 24.574 | $-1.003$ | 0.593 | 65.1% of peak | — |
| $k=-1$ solar alias | 24.577 | $-1.000$ | 0.554 | 60.7% of peak | — |
| $k=+1$ solar alias | 26.577 | $+1.000$ | 0.563 | 61.7% of peak | — |
| $k=+1$ sidereal alias | 26.580 | $+1.003$ | 0.561 | 61.6% of peak | — |
| $k=+2$ solar alias | 27.577 | $+2.000$ | 0.092 | 10.0% of peak | — |
| $k=+2$ sidereal alias | 27.582 | $+2.005$ | 0.125 | 13.7% of peak | — |
| Residual $f_0 - f_{\mathrm{orb}}$ | 25.5699 | $-0.00695$ | 0.238 | #1 peak in residuals | $\approx 144$ |
| Residual $f_0 + f_{\mathrm{orb}}$ | 25.5838 | $+0.00695$ | 0.176 | #2 peak in residuals | $\approx 144$ |

### Appendix C: Detector Calibration and Reproducibility Notes

The 2016 November 23 TAU 8-inch CCD frames were manually reduced in AstroImageJ using master dark (`mdark.fits`) and master sky flat-field (`mflat.fits`) frames, aligned in batches of $50$ exposures, and calibrated differentially against `C1`–`C3` with constant circular apertures ($r_{\mathrm{ap}} = 6.5\;\mathrm{px}$). For archival TESS 2-minute products, bias, dark, flat-field, sky subtraction, and aperture crowding corrections are applied automatically by the NASA SPOC pipeline (`PDCSAP_FLUX`). ZTF PSF photometry is likewise pipeline-calibrated at Palomar Observatory. All analysis scripts, processed CSV tables, summary JSON outputs, and SHA-256 raw-file checksums are hosted at `https://github.com/Mdanniyel/bl-cam-research`.
