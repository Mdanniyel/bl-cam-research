# <!-- TITLE: כותרת המאמר בעברית ובאנגלית -->

**כותרת (עברית):** <!-- template: e.g., ניתוח פולסציה ופוטומטריה חללית-קרקעית של הכוכב המשתנה BL Cam (SX Phoenicis) וכוכבי השוואה -->  
**Title (English):** <!-- template: e.g., Pulsation and Light-Curve Analysis of the SX Phoenicis Variable BL Cam and Comparison Stars -->  
**מחברים / Authors:** <!-- template: Author Name(s), Course / Institution -->  
**תאריך עדכון / Date:** <!-- source: outputs/metrics.json (generated_at_utc) -->

---

## תקציר / Abstract
<!-- source: data/processed/ -->
<!-- source: outputs/metrics.json -->
<!--
כלול/י כאן תקציר קצר בעברית המסכם:
1. מטרת המחקר (ניתוח הכוכב המשתנה BL Cam מסוג SX Phoenicis וכוכבי השוואה).
2. מקורות הנתונים הממשיים שנבדקו (TESS/MAST, ZTF/IRSA, Gaia DR3, ספרות arXiv).
3. התדירות והמחזור הדומיננטיים שהתקבלו מניתוח Lomb-Scargle.
4. מגבלות עיקריות (חוסר בסקטורים, אפקטי קדנס, זיהום אור או קוצר זמן).
-->

---

## 1. מבוא והקשר המטרה / Introduction & Target Context
<!-- source: literature/references.bib -->
<!-- source: literature/sources.md -->

### 1.1 כוכבים משתנים מסוג SX Phoenicis ו-δ Scuti
<!-- source: literature/references.bib (szewczuk2026) -->
הסבר על מיקומם בדיאגרמת H-R, השתייכות אוכלוסייה II לעומת אוכלוסייה I, מטאליות נמוכה, תקופות פולסציה קצרות ואמפליטודות גבוהות.

### 1.2 הכוכב BL Camelopardalis (BL Cam / GD 428)
<!-- source: literature/sources.md -->
<!-- source: data/processed/gaia_summary.csv -->
תיאור המטרה: זיהוי בקטלוגים (TIC, Gaia DR3, 2MASS), פרמטרים אסטרומטריים ופוטומטריים מ-Gaia DR3, סקירת מחקרים קודמים (כולל `arXiv:2608.19076` ו-`arXiv:1103.3070`) והצעת כפילות/מערכת משולשת מדיאגרמות O−C.

### 1.3 כוכבי ההשוואה (SX Phe / δ Scuti)
<!-- source: data/processed/comparison_summary.csv -->
הצגת כוכבי ההשוואה שנבחרו לצורך הקשר תצפיתי ואסטרוסיסמי (למשל SX Phe, CY Aqr, DY Peg, XX Cyg או AI Vel — רק אלו שעבורם הורדו ונותחו נתונים ממשיים).

---

## 2. נתונים ועיבוד / Data & Reduction
<!-- source: data/raw/manifest.json -->

### 2.1 מקורות הנתונים ושרשרת השחזור
<!-- source: data/raw/manifest.json -->
פירוט מדויק של כל קובץ שהורד: שרת מקור (MAST/TESS, IRSA/ZTF, Gaia TAP), תאריך ושעת הורדה (UTC), קדנס (cadence), מסננים, מספר תצפיות ו-SHA-256.

### 2.2 סינון איכות ובדיקת מערכת זמן (BJD/BTJD)
<!-- source: src/analyze_data.py -->
<!-- source: outputs/metrics.json -->
תיאור דגלי איכות (QUALITY flags ב-TESS, סינון NaN וערכים חריגים), המרת זמנים ומערכות ייחוס (`BTJD = BJD - 2457000`, `HMJD` / `MJD` ב-ZTF אם קיימים בנתונים), והדגשת אי-ודאות או פערים בכיסוי הזמן.

### 2.3 ניקוי מגמה (Detrending)
<!-- source: data/processed/ -->
תיאור הפחתת ממוצע/מדיאן, חלוקת שטף בממוצע או המרה ל-ppm / mmag, וטענה מפורשת אם בוצעה הסרת מגמה ליניארית/פולינומיאלית בלבד.

---

## 3. ניתוח מחזור ותדירויות / Period & Frequency Analysis
<!-- source: outputs/metrics.json -->
<!-- source: data/processed/periodogram_peaks.csv -->

### 3.1 עקומת אור ופריודוגרמת Lomb-Scargle
<!-- source: outputs/figures/ -->
הצגת עקומת האור המקופלת בפאזה (`phase-folded light curve`) ופריודוגרמת Lomb-Scargle, כולל תדירות דומיננטית $f_0$, מחזור $P_0$, אמפליטודה, ומדד מובהקות/FAP.

### 3.2 אבחון הרמוניות וקדם-הלבנה (Pre-whitening Diagnostics)
<!-- source: data/processed/prewhitening_preliminary.csv -->
<!-- WARNING: סמן במפורש כתוצאות ראשוניות (preliminary) אם לא בוצע אימות בלתי-תלוי מלא -->
פירוט הרמוניות של $f_0$ ושיאים שיוריים (residuals) לאחר הפחתת מודל סינוסואידי, תוך סימון מפורש של מגבלות הרזולוציה וה-Nyquist frequency.

---

## 4. ניתוח O−C וכוכבי השוואה / O−C & Comparison Stars
<!-- source: data/processed/oc_residuals.csv -->
<!-- source: data/processed/comparison_summary.csv -->

### 4.1 בדיקת זמני מקסימום ושאריות O−C
<!-- source: data/processed/oc_residuals.csv -->
<!-- source: outputs/figures/ -->
תיאור השיטה לזיהוי זמני מקסימום מקומיים מתוך הנתונים שהורדו בפועל, חישוב אפמריס ליניארי, והצגת שאריות O−C (אם בסיס הזמן קצר מדי לקביעת מסלול ארוך-טווח, לציין זאת במפורש).

### 4.2 טבלת השוואה עם כוכבי SX Phe / δ Scuti
<!-- source: data/processed/comparison_summary.csv -->
טבלה מסכמת עם פרמטרי Gaia DR3 ו-TESS (אם זמינים) של BL Cam ושל כוכבי ההשוואה.

---

## 5. דיון ומגבלות / Discussion & Caveats
<!-- source: paper/limitations.md -->
דיון בתוצאות ביחס לספרות (`arXiv:2608.19076`, `arXiv:1103.3070`, ומחקרי O−C קלאסיים), כולל ניתוח מפורט של מגבלות המדידה:
- סקטורים חסרים או פערים בכיסוי
- מגבלות קדנס וזמן חשיפה
- זיהום אור / blending בפיקסלים גדולים של TESS
- שאלות פתוחות להמשך מחקר

---

## 6. סיכום ומסקנות / Conclusion
<!-- source: outputs/metrics.json -->
סיכום תמציתי של הממצאים המאומתים בלבד, ללא אקסטרפולציות.

---

## 7. מקורות / References
<!-- source: literature/references.bib -->
רשימת מקורות מאומתת מתוך `literature/references.bib`.
