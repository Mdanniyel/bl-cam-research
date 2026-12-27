# ניתוח פולסציה ופוטומטריה חללית-קרקעית של הכוכב המשתנה BL Cam (SX Phoenicis) וכוכבי השוואה

**Title (English):** Pulsation and Light-Curve Analysis of the SX Phoenicis Variable BL Cam and Comparison Stars  
**סוג מסמך:** טיוטת מאמר אקדמי לתואר ראשון (מבוססת נתונים אמיתיים ושחזור מלא)  
**תאריך הפקה:** `2026-12-27` (`outputs/metrics.json`)

---

## תקציר

<!-- source: outputs/metrics.json -->
<!-- source: data/processed/comparison_summary.csv -->
במחקר זה נערך ניתוח פוטומטרי ואסטרוסיסמי ראשוני ובר-שחזור של הכוכב המשתנה מסוג SX Phoenicis — **BL Camelopardalis (`BL Cam`, `TIC 392774261`)** — בהשוואה לשני כוכבי SX Phe נוספים (**`SX Phe`** ו-**`CY Aqr`**). הניתוח מתבסס אך ורק על תצפיות אמיתיות שהורדו מארכיון MAST/TESS (קדנס של `120.0` שניות, עמודת `PDCSAP_FLUX`), סקר ZTF/IRSA (פס `g`, בסיס זמן של `2,655.78` ימים), ונתוני קטלוג Gaia DR3 ו-TIC v8, לצד סקירת ספרות מאומתת מ-arXiv (`13` הפניות).

בפריודוגרמת Lomb-Scargle של עקומת האור של `BL Cam` מ-TESS סקטור 19 (`N = 16,730` נקודות עם `QUALITY == 0`) נמצאה תדירות פולסציה דומיננטית של `f0 = 25.57636 d⁻¹` (מחזור `P0 = 0.039099` ימים, כלומר `56.302` דקות) וחצי-אמפליטודה של `94.71 mmag` (`FAP ≈ 0`, טווח `P99−P01 = 221.07 mmag`). תדירות זו מאוששת גם מתוך נתוני ZTF בפס `g` (`N = 536`, `f0 = 25.57682 d⁻¹`, `FAP = 8.09 × 10⁻²⁹²`). קדם-הלבנה ראשונית (`preliminary_unverified`) חשפה את ההרמוניות `2f0` (`51.15668 d⁻¹`) ו-`3f0` (`76.73567 d⁻¹`) וכן מועמד לתדירות בלתי-תלויה ב-`25.25019 d⁻¹` (אמפליטודה `5.17 mmag`, `SNR = 18.9`). בדיקת O−C על `597` מקסימומים ב-TESS הניבה סטיית תקן `RMS = 48.87` שניות לאורך `24.91` ימים — בסיס זמן קצר מדי להערכת מסלולים כפוליים ארוכי-טווח. מגבלות עיקריות, ובהן זיהום אור חלקי (`CROWDSAP = 0.856`), היעדר סקטורי TESS נוספים, ופערים זמניים מול שרת Gaia DR3 TAP עבור `BL Cam`, מתועדות במלואן ב-[`paper/limitations.md`](limitations.md).

---

## 1. מבוא והקשר המטרה

### 1.1 כוכבים משתנים מסוג SX Phoenicis ו-δ Scuti
<!-- source: literature/references.bib -->
כוכבים משתנים מסוג SX Phoenicis (SX Phe) הם פולסאטורים קצרי-מחזור הדומים בתכונותיהם הפיזיקליות לכוכבי δ Scuti (δ Sct), אך משתייכים לאוכלוסייה II (Population II) ומתאפיינים במטאליות נמוכה וגיל מתקדם [@szewczuk2026_9076]. ניתוח שינויי מחזור והשוואה בין פולסאטורים מסוג δ Sct ו-SX Phe מהווים כלי מרכזי לבחינת אבולוציה כוכבית ואסטרוסיסמולוגיה ברצועת חוסר היציבות הקלאסית [@breger1998_2076; @antoci2019_2018; @ziaali2025_6780].

### 1.2 הכוכב BL Camelopardalis (BL Cam / GD 428)
<!-- source: literature/sources.md -->
<!-- source: literature/references.bib -->
`BL Cam` (הידוע גם כ-`GD 428`, `TIC 392774261`) הוא אחד מכוכבי ה-SX Phe המעטים המוכרים בשדה הגלקטי מחוץ לצבירים כדוריים, והעני ביותר במתכות הידוע מסוגו בשדה [@szewczuk2026_9076]. מחקרים ספקטרוסקופיים ופוטומטריים קודמים תיעדו פולסציה דומיננטית בעלת מחזור של כ-`56.3` דקות ותוכן תדירויות עשיר [@alvarez2011_3070; @zong2019_2557; @abdelsabour2022_5080]. נוסף על כך, דיאגרמות O−C ממספר מחקרים הציעו ש-`BL Cam` הוא מערכת בינארית ואולי אף משולשת היררכית [@fauvaud2010_2748; @szewczuk2026_9076], אם כי הפתרונות המסלוליים שהוצעו בספרות נבדלים זה מזה במידה ניכרת.

### 1.3 כוכבי ההשוואה
<!-- source: data/processed/comparison_summary.csv -->
<!-- source: data/processed/gaia_summary.csv -->
להצבת `BL Cam` בהקשר תצפיתי ואסטרוסיסמי נבחרו חמישה כוכבי השוואה (`SX Phe`, `CY Aqr`, `DY Peg`, `XX Cyg`, `AI Vel`). ממחקרים קודמים בולטים במיוחד `CY Aqr` (מערכת משולשת עם מחזור פולסציה דומיננטי קצר [@lian2025_4189]), `XX Cyg` (כוכב SX Phe בעל וריאציות בהרמוניות [@niu2023_9477]), ו-`AI Vel` (אב-טיפוס של כוכבי HADS / δ Sct [@walczak2026_4796]). בעבודה זו הורדו ונותחו עקומות אור TESS של **`SX Phe`** ו-**`CY Aqr`** לצד `BL Cam`, בעוד שנתוני Gaia DR3 נאספו עבור כל חמשת כוכבי ההשוואה (טבלה 1).

| כוכב | סיווג | `TIC ID` | Gaia DR3 `G` (mag) | פאראלקס (mas) | מרחק (pc) | `T_eff` (K) | `log g` | `[M/H]` | `RUWE` | `contratio` (TIC) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `SX Phe` | SX Phe | `224285325` | `7.259` | `12.052 ± 0.021` | `82.97 ± 0.14` | `7165` | `3.97` | `-2.09` | `0.973` | `0.0004` |
| `CY Aqr` | SX Phe | `422412568` | `11.001` | `2.385 ± 0.020` | `419.25 ± 3.48` | `7153` | `3.98` | `-1.97` | `0.968` | `0.0044` |
| `DY Peg` | SX Phe | `218046347` | `10.327` | `2.459 ± 0.045` | `406.71 ± 7.48` | `7207` | `3.96` | `-1.12` | `1.359` | `0.0120` |
| `XX Cyg` | SX Phe | `233310793` | `11.854` | `0.860 ± 0.017` | `1162.92 ± 23.14` | `7076` | `3.70` | `-0.56` | `1.017` | `0.1764` |
| `AI Vel` | HADS / δ Sct | `81709032` | `6.518` | `9.970 ± 0.019` | `100.30 ± 0.19` | `7188` | `3.66` | `-1.33` | `0.940` | `0.0281` |

*טבלה 1: פרמטרי Gaia DR3 ו-TIC v8 עבור כוכבי ההשוואה מתוך `data/processed/gaia_summary.csv`. השורה עבור `BL Cam` (`TIC 392774261`, `Tmag = 12.697`, `contratio = 0.1284`) לא נשמרה ב-`gaia_summary.csv` עקב שגיאת `HTTP 503` זמנית בשרת Gaia TAP (ראו [`paper/limitations.md`](limitations.md)).*

---

## 2. נתונים ועיבוד

### 2.1 מקורות הנתונים ושרשרת השחזור
<!-- source: data/raw/manifest.json -->
כל קובצי הנתונים הגולמיים מנוהלים באמצעות `src/fetch_data.py` ומתועדים עם חותמת זמן וגיבוב `SHA-256` ב-`data/raw/manifest.json`. קובצי התצפית המרכזיים שנותחו:
- **TESS (`MAST`, SPOC 2-min cadence):**
  - `BL Cam`: Sector 19 (`bl_cam_tess2019331140908-s0019-0000000392774261-0164-s_lc.fits`), מצלמה `2`, שבב `2`.
  - `SX Phe`: Sector 2 (`sx_phe_tess2018234235059-s0002-0000000224285325-0121-s_lc.fits`).
  - `CY Aqr`: Sector 42 (`cy_aqr_tess2021232031932-s0042-0000000422412568-0213-s_lc.fits`).
- **ZTF (`IRSA`, מסנן `g`):**
  - `BL Cam`: `data/raw/ztf/bl_cam_ztf_gr.csv` (`537` תצפיות גולמיות, `536` עם `catflags == 0`).

### 2.2 סינון איכות, מערכות זמן ונירמול
<!-- source: src/analyze_data.py -->
<!-- source: outputs/metrics.json -->
בעיבוד TESS נעשה שימוש בעמודת `PDCSAP_FLUX` עם סינון ערכים סופיים וחיוביים ועמידה בדגל האיכות `QUALITY == 0`:
- עבור `BL Cam` נשמרו `16,730` מתוך `18,052` נקודות (`baseline = 24.94` ימים, בין `BTJD 1816.089` ל-`1841.024`).
- קדנס המדידה החציוני הוא `120.0` שניות (`f_Nyq = 360.00 d⁻¹`), וזוהה פער אחד של מעל 6 שעות (`n_gaps_gt_6h = 1`).
- השטף נומרל ביחס לחציון (`median_flux = 1,363.27 e⁻/s`) והומר לשינוי מגניטודה יחסי $\Delta T = -2.5 \log_{10}(F / F_{\rm med}) \times 1000\;\text{mmag}$.
- זמני TESS נמצאים במערכת `TDB` (`BTJD = BJD - 2457000`), בעוד שקובץ ZTF מדווח בעמודת `hjd`. לא בוצעה אינטרפולציה למילוי הפערים.

---

## 3. ניתוח מחזור ותדירויות

### 3.1 עקומת אור ופריודוגרמת Lomb-Scargle של BL Cam
<!-- source: outputs/metrics.json -->
<!-- source: outputs/figures/fig1_bl_cam_lightcurve.png -->
<!-- source: outputs/figures/fig2_bl_cam_periodogram_phase.png -->
איור 1 מציג את עקומת האור המלאה של `BL Cam` מסקטור 19 ואת ההתמקדות בחלון של 12 שעות, הממחישה את מחזורי הפולסציה הסדירים והאסימטריים. ניתוח Lomb-Scargle בטווח `0.5–150.0 d⁻¹` (איור 2) הפיק:
- **תדירות דומיננטית:** `f0 = 25.57636 d⁻¹`
- **מחזור דומיננטי:** `P0 = 0.039099 d` (`56.302 min`)
- **חצי-אמפליטודה (התאמה סינוסואידית):** `94.71 mmag`
- **הסתברות אזעקת שווא (`FAP`):** `0.0` (מתחת לרזולוציית הדיוק הנומרי של נקודה צפה)
- **סטיית תקן (`RMS`):** יורדת מ-`69.69 mmag` ל-`19.20 mmag` לאחר הפחתת `f0`.
- **משרעת שיא-לשיא (`P99 − P01`):** `221.07 mmag`.

![עקומת האור של BL Cam ב-TESS סקטור 19 והתמקדות ל-12 שעות](../outputs/figures/fig1_bl_cam_lightcurve.png)

![פריודוגרמת Lomb-Scargle ועקומת אור מקופלת בפאזה עבור BL Cam](../outputs/figures/fig2_bl_cam_periodogram_phase.png)

### 3.2 אבחון קדם-הלבנה ראשוני (Preliminary Pre-whitening)
<!-- source: data/processed/prewhitening_preliminary.csv -->
<!-- source: outputs/figures/fig3_bl_cam_prewhitening.png -->
> **אזהרה מתודולוגית:** תוצאות אלו מסומנות כראשוניות בלבד (`preliminary_unverified`), ללא אימות Monte Carlo או בדיקת תאימות מלאה ל-`PERIOD04`.

טבלה 2 מציגה 6 איטרציות עוקבות של הפחתה סינוסואידית (איור 3 מציג את הספקטרום המקורי מול השיורי):

| שלב | תדירות (`d⁻¹`) | מחזור (`min`) | אמפליטודה (`mmag`) | רעש מקומי (`mmag`) | `SNR` | `RMS` שיורי (`mmag`) | סיווג ראשוני |
|---:|---:|---:|---:|---:|---:|---:|---|
| `1` | `25.57770` | `56.299` | `94.81` | `1.31` | `72.4` | `18.95` | `f0_dominant` |
| `2` | `51.15668` | `28.149` | `21.93` | `0.38` | `57.3` | `10.88` | `2*f0_harmonic` |
| `3` | `25.25019` | `57.029` | `5.17` | `0.27` | `18.9` | `10.25` | `independent_candidate` |
| `4` | `76.73567` | `18.766` | `3.88` | `0.12` | `31.4` | `9.88` | `3*f0_harmonic` |
| `5` | `46.39112` | `31.040` | `3.01` | `0.17` | `18.0` | `9.64` | `independent_candidate` |
| `6` | `50.82918` | `28.330` | `2.42` | `0.18` | `13.1` | `9.49` | `2*f0_harmonic`* |

*טבלה 2: 6 התדירויות הראשונות מתוך `data/processed/prewhitening_preliminary.csv`. השיא השישי (`50.82918 d⁻¹`) סווג אוטומטית כ-`2*f0_harmonic`, אך למעשה קרוב מאוד לתדירות הקומבינציה `f0 + f3 ≈ 50.82789 d⁻¹` ומחייב אימות ייעודי. השיא השלישי (`25.25019 d⁻¹`) תואם היטב לתדירות הבלתי-תלויה המדווחת בספרות (`25.247 d⁻¹`, [@zong2019_2557]).*

![ספקטרום אמפליטודה לפני ואחרי 6 שלבי קדם-הלבנה ראשוניים](../outputs/figures/fig3_bl_cam_prewhitening.png)

### 3.3 אימות מול נתוני ZTF בפס g
<!-- source: outputs/metrics.json -->
<!-- source: outputs/figures/fig5_bl_cam_ztf.png -->
עקומת האור מ-ZTF בפס `g` (`N = 536` נקודות `catflags == 0`, בסיס זמן `2,655.78` ימים בין `HJD 2458312.98` ל-`2460968.76`) מציגה חציון `13.366 mag` וסטיית תקן `0.124 mag`. פריודוגרמת Lomb-Scargle ממוקדת לטווח `20–30 d⁻¹` מחזירה **`f0 = 25.57682 d⁻¹`** (`P0 = 0.039098 d`, `FAP = 8.09 × 10⁻²⁹²`), בהתאמה גבוהה לתוצאת TESS. כפי שמוצג בחלונית הימנית של איור 5, קיפול פאזה של נתוני ZTF לפי `f0` מסקטור TESS יחיד גורם למריחה בפאזה עקב בסיס הזמן הארוך (`7.27` שנים).

![עקומת אור ZTF בפס g וקיפול פאזה של BL Cam](../outputs/figures/fig5_bl_cam_ztf.png)

---

## 4. ניתוח O−C וכוכבי השוואה

### 4.1 זמני מקסימום ושאריות O−C מתוך TESS
<!-- source: data/processed/oc_residuals.csv -->
<!-- source: outputs/figures/fig4_bl_cam_oc_residuals.png -->
באמצעות התאמה ריבועית מקומית סביב פסגות האור (מינימום `ΔT`), זוהו **`597`** זמני מקסימום לאורך `24.91` ימים. התאמת אפמריס ליניארי נתנה:
- `T0 = 1816.10036 BTJD`
- `P_lin = 0.03909669 d` (`56.299 min`)
- סטיית תקן שאריות: **`RMS = 48.87 s`** (טווח `[-138.6, +142.3] s`).

![שאריות O−C של BL Cam מתוך TESS סקטור 19](../outputs/figures/fig4_bl_cam_oc_residuals.png)

בהתאם לספרות, וריאציות אפקט זמן מעבר האור (LTTE) המיוחסות למסלולים כפוליים/משולשים ב-`BL Cam` משתרעות על פני סדרי גודל של `144` ימים עד עשורים [@fauvaud2010_2748; @szewczuk2026_9076]. לפיכך, סקטור TESS יחיד אינו מאפשר לפסוק בין הפתרונות המסלוליים השונים.

### 4.2 השוואה עם `SX Phe` ו-`CY Aqr`
<!-- source: data/processed/comparison_summary.csv -->
<!-- source: outputs/figures/fig6_comparison_stars.png -->
טבלה 3 ואיור 6 מסכמים את התכונות הפולסציוניות שנמדדו בצינור אחיד מתוך נתוני TESS (קדנס `120.0` שניות, `PDCSAP_FLUX`):

| כוכב | סקטור | `N` (`QUALITY=0`) | בסיס זמן (`d`) | `CROWDSAP` | `f0` (`d⁻¹`) | `P0` (`min`) | `A0` (`mmag`) | `P99−P01` (`mmag`) | `RMS` (`mmag`) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `BL Cam` | `19` | `16,730` | `24.94` | `0.8562` | `25.57937` | `56.295` | `94.43` | `221.07` | `69.69` |
| `SX Phe` | `2` | `18,283` | `27.41` | `0.9996` | `18.19275` | `79.152` | `140.25` | `402.41` | `109.79` |
| `CY Aqr` | `42` | `9,603` | `22.82` | `0.9984` | `16.38297` | `87.896` | `195.86` | `472.98` | `154.95` |

*טבלה 3: השוואת פרמטרי פולסציה מתוך `data/processed/comparison_summary.csv`.*

![עקומות אור מקופלות בפאזה עבור BL Cam, CY Aqr ו-SX Phe](../outputs/figures/fig6_comparison_stars.png)

`BL Cam` מציג את המחזור הקצר ביותר (`56.30 min`) ואת חצי-האמפליטודה הנמוכה ביותר (`94.43 mmag`) מבין שלושת הכוכבים שנותחו. יש להתחשב בכך שערך `CROWDSAP = 0.8562` של `BL Cam` נמוך משמעותית מזה של `SX Phe` (`0.9996`) ושל `CY Aqr` (`0.9984`), כך שזיהום אור חלקי צפוי להשפיע יותר על עומק הפולסציה הנמדד עבור `BL Cam`.

---

## 5. דיון ומגבלות

<!-- source: paper/limitations.md -->
התדירות הדומיננטית `f0 ≈ 25.576–25.579 d⁻¹` מתיישבת במלואה עם הספרות הקלאסית והעדכנית [@alvarez2011_3070; @zong2019_2557; @szewczuk2026_9076], והיכולת לשחזרה משני סקרים בלתי-תלויים (TESS מהחלל ו-ZTF מהקרקע) מחזקת את אמינות המדידה. עם זאת, יש להדגיש מספר מגבלות קריטיות:
1. **סקטור יחיד ב-TESS:** כיסוי של `24.94` ימים בלבד מגביל את רזולוציית התדירות ($\sim 0.04\,\text{d}^{-1}$) ואינו מאפשר חקירת מסלולים ארוכי-טווח.
2. **חוסר עקביות בקובצי השוואה:** עבור `DY Peg`, `XX Cyg` ו-`AI Vel` לא הורדו קובצי TESS SPOC בריצה זו, ונתוני ZTF עבור `BL Cam` מוגבלים לפס `g` בלבד.
3. **זמינות Gaia DR3:** שרת ESA Gaia TAP החזיר שגיאת `HTTP 503` זמנית בניסיון השמירה המחודש של `BL Cam` (פירוט מלא ב-[`paper/limitations.md`](limitations.md)).
4. **סיווג קדם-הלבנה:** ה-`SNR` והסיווג של השיא השישי (`50.82918 d⁻¹`) מחייבים ניתוח המשך מדויק להבחנה בין הרמוניות לתדירויות קומבינציה (`f0 + f3`).

---

## 6. סיכום ומסקנות

הקמנו צינור מחקר מלא ובר-שחזור לבחינת הכוכב המשתנה `BL Cam` בהשוואה לכוכבי `SX Phe` אחרים:
1. מנתוני TESS סקטור 19 ו-ZTF בפס `g` אוששה הפולסציה הדומיננטית של `BL Cam` ב-`f0 ≈ 25.576 d⁻¹` (`P0 ≈ 56.30 min`).
2. זוהו ההרמוניות `2f0` ו-`3f0` ומועמד לתדירות בלתי-תלויה (`25.25019 d⁻¹`), בהתאמה ראשונית למחקרים קודמים.
3. בהשוואה ל-`SX Phe` (`79.15 min`) ו-`CY Aqr` (`87.90 min`), `BL Cam` הוא הקצר-מחזור ביותר במדגם, אך גם בעל כיסוי הצפיפות הנמוך ביותר (`CROWDSAP = 0.8562`).
4. העמקת העבודה תחייב שילוב סקטורי TESS נוספים, איחוד מערכת זמנים `BJD_TDB` עם ZTF (כולל פס `r`) והשלמת שאילתת Gaia DR3 עבור `BL Cam`.

---

## 7. מקורות

<!-- source: literature/references.bib -->
רשימת המקורות המלאה והמאומתת מנוהלת ב-`literature/references.bib` ובאינדקס `literature/sources.md`:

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
