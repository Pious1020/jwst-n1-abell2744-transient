# Filing sheet: new JWST point source of November 2026

Prepared 23 December 2026. Nothing has been sent. Checked by two separate sets of code (`../agents/jwst/`, and `src/` here).

## Before filing (a person must do this; the TNS site refuses scripts)
Search https://www.wis-tns.org/search at RA 3.615009, Dec -30.499415, radius 3 arcsec. **If anything is there, stop: it has been reported.**
The images belong to the LAPIS programme (GO 10790, PI Tacchella). Members of that team run JWST supernova searches, so they may have reported it already.

## AT report fields
| Field | Value |
|---|---|
| RA, Dec (J2000) | 00:14:27.602, -30:29:57.90 (3.615009, -30.499415) |
| Position error | 0.03 arcsec in each direction |
| Discovery date (UT) | 2026-11-07 00:44 (middle of the first visit; exposures 00:27 to 01:00) |
| AT type | PSN (possible supernova) |
| Internal name | your choice |
| Host redshift | leave empty (not known) |
| Reporting group, data source group | None, unless you belong to one |
| Reporter | your own name, as you want it to appear |
| Proprietary period | none; the images are public |

## Last non-detection
| Date (UT) | Filter | 5-sigma limit (AB) | Exposure | Instrument |
|---|---|---|---|---|
| 2024-07-31 01:20 | F200W | 29.1 | 10,050 s | JWST NIRCam |
| 2024-07-31 01:20 | F444W | 28.8 | 10,050 s | JWST NIRCam |
Also absent on 31 July 2023 (F115W to F480M). A faint galaxy, 14 nJy in F200W (AB 28.5), lies at the place in both years.

## Photometry (new light only: July 2024 image subtracted)
| Date (UT, middle) | MJD | Filter | nJy | AB mag | Exposure |
|---|---|---|---|---|---|
| 2026-11-07 00:44 | 61351.0306 | F200W | 112 +- 5 | 26.27 +- 0.05 | 1,632 s |
| 2026-11-07 00:44 | 61351.0306 | F444W | 71 +- 7 | 26.8 +- 0.1 | 1,632 s |
| 2026-11-13 21:02 | 61357.8766 | F200W | 100 +- 5 | 26.40 +- 0.05 | 1,632 s |
| 2026-11-13 21:02 | 61357.8766 | F356W | 87 +- 5 | 26.55 +- 0.06 | 1,632 s |
Star-profile fits. Apertures give 5 to 17 per cent less; the errors above allow for part of that, not all.

## Text for the remarks box
> Found in public JWST/NIRCam images of programme GO 10790 (LAPIS, PI Tacchella) by comparison with GO 2561 (UNCOVER) images of July 2023 and July 2024. Point source in all 16 single exposures of two visits, 7 and 13 Nov 2026. No motion between visits (below 13 mas, 3 sigma, in 6.85 d). About 11 per cent fainter in F200W after 6.8 d. On a faint galaxy of F200W = 28.5 AB. Search and photometry made with AI assistance. No spectrum; type and redshift unknown.

# Single exposures
Total light in the aperture, host included.
| Exposure | Filter | Detector | Middle (UT) | Pixel x, y | nJy | S/N | Width (arcsec) |
|---|---|---|---|---|---|---|---|
| jw10790072001_02201_00001_nrcb2 | F200W | NRCB2 | 2026-11-07 00:31 | 1679, 873 | 125 +- 7 | 19 | 0.073 |
| jw10790072001_02201_00001_nrcblong | F444W | NRCBLONG | 2026-11-07 00:31 | 1872, 412 | 80 +- 9 | 9 | 0.148 |
| jw10790072001_02201_00002_nrcb2 | F200W | NRCB2 | 2026-11-07 00:39 | 1641, 1011 | 110 +- 7 | 17 | 0.069 |
| jw10790072001_02201_00002_nrcblong | F444W | NRCBLONG | 2026-11-07 00:39 | 1852, 480 | 61 +- 10 | 6 | 0.137 |
| jw10790072001_02201_00003_nrcb2 | F200W | NRCB2 | 2026-11-07 00:48 | 1543, 909 | 128 +- 6 | 21 | 0.070 |
| jw10790072001_02201_00003_nrcblong | F444W | NRCBLONG | 2026-11-07 00:48 | 1805, 430 | 63 +- 9 | 7 | 0.135 |
| jw10790072001_02201_00004_nrcb2 | F200W | NRCB2 | 2026-11-07 00:56 | 1604, 957 | 128 +- 7 | 20 | 0.068 |
| jw10790072001_02201_00004_nrcblong | F444W | NRCBLONG | 2026-11-07 00:56 | 1835, 453 | 54 +- 9 | 6 | 0.159 |
| jw10790023001_03201_00001_nrcb4 | F200W | NRCB4 | 2026-11-13 20:49 | 1743, 700 | 107 +- 6 | 18 | 0.070 |
| jw10790023001_03201_00001_nrcblong | F356W | NRCBLONG | 2026-11-13 20:49 | 824, 325 | 78 +- 6 | 12 | 0.120 |
| jw10790023001_03201_00002_nrcblong | F356W | NRCBLONG | 2026-11-13 20:57 | 804, 393 | 88 +- 6 | 14 | 0.109 * |
| jw10790023001_03201_00002_nrcb4 | F200W | NRCB4 | 2026-11-13 20:57 | 1702, 837 | 72 +- 6 | 12 | 0.069 * |
| jw10790023001_03201_00003_nrcb4 | F200W | NRCB4 | 2026-11-13 21:06 | 1606, 733 | 129 +- 6 | 21 | 0.071 |
| jw10790023001_03201_00003_nrcblong | F356W | NRCBLONG | 2026-11-13 21:06 | 758, 342 | 91 +- 7 | 14 | 0.130 |
| jw10790023001_03201_00004_nrcb4 | F200W | NRCB4 | 2026-11-13 21:15 | 1666, 782 | 117 +- 6 | 19 | 0.065 |
| jw10790023001_03201_00004_nrcblong | F356W | NRCBLONG | 2026-11-13 21:15 | 787, 366 | 82 +- 6 | 13 | 0.131 |

\* One flagged pixel in the core; left out of the averages. Field stars measure 0.073 (F200W), 0.140 (F356W) and 0.166 arcsec (F444W).

# Why it is real
- **Not a cosmic ray:** 16 of 16 exposures, S/N 6 to 21.
- **Not a detector ghost or hot pixel:** a different pixel in every exposure (up to 140 pixels apart), two short-wave detectors, one long-wave, three filters.
- **Not an asteroid or comet:** it moved by E -1.9 +- 3.6 and N -0.1 +- 2.7 mas in 6.85 days, measured against nine or ten galaxies. JWST itself moved about 0.12 AU in that time, which shifts even a body at 1,000 AU by up to about 24 arcsec. This is stronger than a catalogue look-up. (NASA's look-up does not accept JWST as an observing place, and gave no answer.)
- **Not a variable star of the past:** absent in July 2023 and July 2024 down to about 29.

# What it probably is
A supernova. The agent's fits prefer redshift 1 to 3, loosely. An active galactic nucleus flaring in the faint galaxy is possible: the source sits within about 0.1 arcsec of it.

# Not checked
The live TNS site. Everything else asked (ADS full text, arXiv, Skydex, Zenodo, OpenAlex, GitHub, VSX, SIMBAD) has nothing at this place.
