# JWST/NIRCam November 2026 Point-Source Transient in the Abell 2744 Field (`N1`)

**Status:** unrefereed transient candidate (no spectrum; type and redshift unknown), packaged 24 December 2026 for immediate archival timestamping while TNS registration/submission proceeds.

A new point source (**N1**, `RA 00:14:27.602, Dec -30:29:57.90` / `3.615009, -30.499415` J2000, `±0.03"` per axis) appears in public **JWST/NIRCam** parallel images of programme **GO 10790 (LAPIS, PI Tacchella)** on **7 and 13 November 2026**, absent from **GO 2561 (UNCOVER)** mosaics of **31 July 2023** and **31 July 2024** down to `~29 AB`. It is detected cleanly in **all 16 single calibrated exposures** (S/N `6–21`) across two visits, three filters (`F200W`, `F356W`, `F444W`), and three detectors (`NRCB2`, `NRCB4`, `NRCBLONG`), fading ~11% in `F200W` over `6.85 d`.

## Difference Photometry (July 2024 Host Subtracted; Star-Profile Fits)

| Date (UT, middle) | MJD | Filter | New flux (`nJy`) | AB mag | Exposure |
|---|---|---|---:|---:|---:|
| `2026-11-07 00:44` | `61351.0306` | `F200W` | `112 ± 5` | `26.27 ± 0.05` | `1,632 s` |
| `2026-11-07 00:44` | `61351.0306` | `F444W` | `71 ± 7` | `26.8 ± 0.1` | `1,632 s` |
| `2026-11-13 21:02` | `61357.8766` | `F200W` | `100 ± 5` | `26.40 ± 0.05` | `1,632 s` |
| `2026-11-13 21:02` | `61357.8766` | `F356W` | `87 ± 5` | `26.55 ± 0.06` | `1,632 s` |

- **Last non-detection (`2024-07-31 01:20 UT`, `10,050 s` each):** `F200W > 29.1 AB` (5σ), `F444W > 28.8 AB` (5σ). Also absent `2023-07-31` (`F115W`–`F480M`).
- **Host galaxy:** faint source at `~14 nJy` in `F200W` (`AB 28.5`) visible in both 2023 and 2024 within `~0.1"`.
- **Aperture comparison:** aperture photometry reads 5–17% fainter than the star-profile fits above (earlier independent reduction in the parent lane gave `F200W = 106` and `95 nJy`, `F356W = 82 nJy`, `F444W = 63 nJy`). The quoted uncertainties include part, not all, of that method spread.
- **Per-exposure table:** `data/exposures.csv` holds all 16 single-exposure aperture measurements (total light, host included). Two exposures have one flagged pixel in the core (`DO_NOT_USE:1` on `jw10790023001_03201_00002_nrcb4` and `jw10790023001_03201_00002_nrcblong`) and are excluded from visit averages.

## Why It Is Real (Independent Checks)
- **Not a cosmic ray:** present in 16/16 single exposures at S/N `5.9–21.2` (`6–21` rounded).
- **Not a detector ghost or hot pixel:** lands on different detector pixels in every exposure (up to `143.5` px apart in `NRCB2`, `142.9` px in `NRCB4`, and `1,116.7` px across the two `NRCBLONG` visits), two short-wave detectors, one long-wave detector, and three filters.
- **Point source:** measured FWHMs match stacked field stars (`0.073"` in `F200W`, `0.140"` in `F356W`, `0.166"` in `F444W`).
- **Not a solar-system body:** measured shift between 7 and 13 Nov 2026 against 9–10 field galaxies is `E -1.9 ± 3.6 mas`, `N -0.1 ± 2.7 mas` (`< 13 mas` at 3σ in `6.85 d`). Over that interval JWST moved `~0.12 AU`, which shifts even a body at `1,000 AU` by up to `~24"`.
- **Not a past persistent variable:** absent in July 2023 and July 2024 down to `~29 AB`.

## Coordinate Note
Initial search seed in `code/check.py` and `code/still.py` was `3.615001, -30.499414`; astrometric tie to the August 2023 UNCOVER mosaic refines this by `~25 mas` to **`00:14:27.602, -30:29:57.90` (`3.615009, -30.499415`)**.

## Interpretation & Caveats
- Likely an ordinary supernova (`z ~ 1–3`, loose photometric estimate; colour fits suffer known low-`z` bias) or an AGN/nuclear flare in the faint galaxy (`~0.1"` offset). **No spectrum; type and redshift unknown.**
- Note: public GO 10790 (**LAPIS**, PI Tacchella) images are used; that team conducts JWST transient searches and may independently analyze the same frames.

## Prior-Claim Checks
- **Live TNS (`wis-tns.org`, 24 Dec 2026):** `3.615009, -30.499415`, radius `5"`, all time → **`No results found`** (positive controls `AT 2022zyh` and `SN 2025ogs` recovered).
- **NASA ADS full text (API token, 24 Dec 2026):** 0 hits for `GO 10790 + Abell 2744` and `LAPIS + Abell 2744 + supernova`.
- **Skydex live `llms.txt` (2,382 entries, 24 Dec 2026) & `rubin.community`:** 0 hits.
- **arXiv, Zenodo, OpenAlex, GitHub, VSX (22 Dec 2026):** 0 hits. Newer than PLATE I (`arXiv:2608.20781`, 2022–2025 epochs) and DeCoursey et al. (2025, TNS AstroNote 217).
- **SIMBAD:** unavailable on 24 December 2026 (CDS outage; CfA mirror timed out).

## Reproducing Summary Checks
```sh
python3 skydex/reproduce.py
```
Uses only the Python standard library on `data/exposures.csv` to verify all 16 exposure rows, `AB` magnitudes, S/N values, detector pixel spans, FWHM ranges, and inverse-variance weighted per-visit total aperture fluxes (excluding `DO_NOT_USE` cores).

## Credits & AI Assistance
Built from public **ESA/NASA/CSA JWST/NIRCam** archival observations from programmes **GO 10790** (LAPIS, PI Tacchella) and **GO 2561** (UNCOVER) via MAST. Search, two independent reduction pipelines, and packaging were performed with AI agents (Claude, Anthropic; Gemini, Google Antigravity) under the author's direction.

## Contents
- `data/`: `exposures.csv` (all 16 calibrated single exposures), `TNS_SHEET.md` (TNS filing sheet).
- `code/`: `check.py`, `still.py`, `newlight.py` (independent single-exposure, astrometry, and difference-photometry scripts).
- `figures/`: `n1.png` (2×4 cutout comparison: 31 Jul 2023, 31 Jul 2024, 7 Nov 2026, 13 Nov 2026).
- `skydex/`: Skydex submission draft (`jwst-n1-abell2744-nov2026-transient.md`) and pure-stdlib verifier (`reproduce.py`).
