---
id: jwst-n1-abell2744-nov2026-transient
name: "JWST/NIRCam November 2026 Point-Source Transient Candidate N1 (Abell 2744 Field)"
short_description: "New 26.3 AB JWST point source in GO 10790 (16/16 exposures, 2 visits), absent in 2023/2024"
subtitle: "RA 00:14:27.602, Dec -30:29:57.90 · F200W 26.27 → 26.40 AB (6.85 d) · <13 mas motion"
claim: "A new point source (N1, RA 00:14:27.602, Dec -30:29:57.90 / 3.615009, -30.499415 J2000, +/-0.03 arcsec per axis) appears in public JWST/NIRCam parallel images of programme GO 10790 (LAPIS, PI Tacchella) on 7 and 13 November 2026, absent in GO 2561 (UNCOVER) mosaics of 31 July 2023 and 31 July 2024 (5-sigma limits: F200W > 29.1 AB, F444W > 28.8 AB). Detected in all 16 single exposures (S/N 6-21) across 2 visits, 3 filters (F200W, F356W, F444W), and 3 detectors (NRCB2, NRCB4, NRCBLONG), on a faint galaxy (F200W = 28.5 AB, 14 nJy). July 2024-subtracted star-profile fits give F200W = 26.27 +- 0.05 AB (112 +- 5 nJy) and F444W = 26.8 +- 0.1 AB (71 +- 7 nJy) on 2026-11-07 00:44 UT, fading ~11% to F200W = 26.40 +- 0.05 AB (100 +- 5 nJy) with F356W = 26.55 +- 0.06 AB (87 +- 5 nJy) on 2026-11-13 21:02 UT. Motion against 9-10 galaxies is E -1.9 +- 3.6 mas, N -0.1 +- 2.7 mas (<13 mas, 3 sigma) in 6.85 d, excluding solar-system bodies. Likely a supernova (loose z ~ 1-3) or nuclear flare; no spectrum."
claim_type: discovery
status: candidate
kind: transient-supernova-candidate
uat:
  - "Supernovae"
  - "Transient sources"
  - "Infrared astronomy"
  - "Active galactic nuclei"
  - "James Webb Space Telescope"
moving: false
discoverer: "Piousvir Singh (@Pious1020), with AI assistance (Claude, Anthropic; Gemini, Google Antigravity)"
discovered_date: "2026-11-07"
viewer: figure
images:
  figure: findings/assets/jwst-n1-abell2744-nov2026-transient/n1.png
  figure_caption: "JWST/NIRCam cutouts centered on N1 (00:14:27.602, -30:29:57.90 J2000; 1 arcsec scale bar): GO 2561 (UNCOVER) non-detections on 31 Jul 2023 and 31 Jul 2024 (faint F200W = 28.5 AB host galaxy only) vs crisp point source in GO 10790 (LAPIS) on 7 Nov 2026 (F200W, F444W) and 13 Nov 2026 (F200W, F356W)."
  crosshair: false
  scale_label: "JWST/NIRCam Abell 2744 field (GO 10790 vs GO 2561)"
coords:
  ra_deg: 3.615009
  dec_deg: -30.499415
identifiers:
  - "GO 10790"
  - "JWST-A2744-N1"
summary_rows:
  - label: Position (J2000)
    value: "00:14:27.602, -30:29:57.90"
    dim: "3.615009, -30.499415 (±0.03\" per axis; 2023 UNCOVER frame)"
  - label: 2026-11-07 00:44 UT
    value: "F200W 26.27 ± 0.05 · F444W 26.8 ± 0.1"
    dim: "112 ± 5 nJy / 71 ± 7 nJy (PSF diff, 1,632 s each)"
  - label: 2026-11-13 21:02 UT
    value: "F200W 26.40 ± 0.05 · F356W 26.55 ± 0.06"
    dim: "100 ± 5 nJy / 87 ± 5 nJy (~11% F200W fade in 6.85 d)"
  - label: Last non-detection
    value: "F200W > 29.1 · F444W > 28.8 (5σ AB)"
    dim: "2024-07-31 01:20 UT (10,050 s); also absent 2023-07-31"
  - label: Motion (6.85 d)
    value: "< 13 mas (3σ)"
    dim: "E −1.9 ± 3.6, N −0.1 ± 2.7 mas vs 9–10 galaxies (JWST moved ~0.12 AU)"
  - label: Exposures
    value: "16 / 16 single frames (S/N 6–21)"
    dim: "NRCB2, NRCB4, NRCBLONG; distinct detector positions"
reproduce:
  command: "python3 findings/code/jwst-n1-abell2744-nov2026-transient/reproduce.py"
  files:
    - path: findings/code/jwst-n1-abell2744-nov2026-transient/reproduce.py
      label: "Pure-stdlib verification of all 16 single-exposure AB mags, S/N, FWHMs, detector spans, and visit means"
  data_inputs: "Public JWST/NIRCam calibrated exposures from GO 10790 (LAPIS, PI Tacchella) and mosaics from GO 2561 (UNCOVER) via MAST. Exposure table, TNS sheet, scripts, and cutout figure archived in the Zenodo bundle."
credit:
  observed_by: "NASA/ESA/CSA JWST/NIRCam — GO 10790 (LAPIS, PI Tacchella) and GO 2561 (UNCOVER)"
  measured_by: "Piousvir Singh (@Pious1020), with two independent AI-assisted reductions (Claude, Anthropic; Gemini, Google Antigravity)"
  found_by: "Piousvir Singh (@Pious1020) with AI agents"
data:
  survey: "JWST/NIRCam (GO 10790, GO 2561)"
  release: "Public MAST exposures (Nov 2026 parallels vs Jul 2023/2024 mosaics)"
  usage_rules: "Public archival data; compact exposure CSV, scripts, and 2×4 cutout figure only."
known_check:
  date: "2026-12-24"
  sources:
    - "Live TNS (wis-tns.org, 24 Dec 2026): RA 3.615009, Dec -30.499415, radius 5 arcsec, all time — No results found (positive controls AT 2022zyh & SN 2025ogs recovered)"
    - "NASA ADS full text (API token, 24 Dec 2026): 0 hits for GO 10790/LAPIS + Abell 2744"
    - "Skydex live llms.txt (2,382 entries, 24 Dec 2026) & rubin.community: 0 hits"
    - "arXiv, Zenodo, OpenAlex, GitHub, VSX (22 Dec 2026): 0 hits (newer than PLATE I arXiv:2608.20781 & DeCoursey+ 2025 TNS AstroNote 217)"
    - "SIMBAD: NOT checked — CDS outage active and CfA mirror timed out on 24 Dec 2026"
  result: "No prior report found as of 24 December 2026. LAPIS (GO 10790) runs JWST transient searches and may independently analyze the same public frames."
reported_to: "TNS submission in progress (Zenodo bundle prepared 2026-12-24)"
---

## Plain-language summary

Comparing newly released public **JWST/NIRCam** parallel images from **GO 10790 (LAPIS, PI Tacchella)** taken on **7 and 13 November 2026** against deep **GO 2561 (UNCOVER)** images from **July 2023 and July 2024** reveals a bright new point source (**N1**) in the Abell 2744 field at **`00:14:27.602, -30:29:57.90` (J2000)**. It sits on a faint host galaxy (`F200W = 28.5 AB`, `14 nJy`), fades ~11% in `F200W` over `6.85 d`, and has no spectrum or confirmed redshift.

## Key results & why it is real

- **16/16 single exposures (S/N `6–21`):** detected across `NRCB2`, `NRCB4`, and `NRCBLONG` in three filters (`F200W`, `F356W`, `F444W`), moving across distinct detector pixels in every exposure — excluding cosmic rays, hot pixels, and detector ghosts.
- **Point-source profile:** FWHMs match stacked field stars (`0.073"` in `F200W`, `0.140"` in `F356W`, `0.166"` in `F444W`).
- **Host-subtracted star-profile photometry (July 2024 subtracted):**
  - `2026-11-07 00:44 UT` (`MJD 61351.0306`): `F200W = 112 ± 5 nJy` (`26.27 ± 0.05 AB`), `F444W = 71 ± 7 nJy` (`26.8 ± 0.1 AB`).
  - `2026-11-13 21:02 UT` (`MJD 61357.8766`): `F200W = 100 ± 5 nJy` (`26.40 ± 0.05 AB`), `F356W = 87 ± 5 nJy` (`26.55 ± 0.06 AB`).
- **Zero measurable motion:** `E -1.9 ± 3.6 mas`, `N -0.1 ± 2.7 mas` over `6.85 d` (`< 13 mas`, 3σ) measured against 9–10 galaxies. Over that interval JWST moved `~0.12 AU`, which shifts even a body at `1,000 AU` by up to `~24"` — ruling out solar-system objects directly.
- **Deep prior non-detections:** absent `2024-07-31 01:20 UT` (`10,050 s`: `F200W > 29.1 AB`, `F444W > 28.8 AB`, 5σ) and `2023-07-31` (`F115W`–`F480M`).

## Caveats

- Likely an ordinary supernova (`z ~ 1–3`, loose photometric fit) or an AGN flare in the faint galaxy (`~0.1"` away). **No spectrum; type and redshift unknown.**
- Aperture photometry yields 5–17% less flux than star-profile fits; quoted errors reflect only part of that difference.
- SIMBAD was down on 24 December 2026 (CDS outage; CfA mirror timed out).
- TNS (`wis-tns.org`) filing is recommended alongside this timestamp since the transient was only ~6–7 weeks old in late December 2026.
