# LAM+ LineScan QC

**Avaatech Line Scan color-data quality control and composite assembly.**

LAM+ LineScan QC is a local Streamlit application for registering Avaatech Line Scan sections, defining physical geometry and analysis crops, performing manual QC, and assembling composite color profiles.

## Quick start

1. Extract the Windows package to a permanent folder.
2. Run `Instalar_LAMplus.bat` and wait for dependency installation.
3. Open the desktop shortcut **LAM+ LineScan QC**.
4. Select Portuguese or English in the sidebar.

## Quick guides and tutorial videos

The application sidebar includes direct downloads for the current user guides and tutorial videos:

- **User manual (Portuguese):** `resources/Manual_LAMplus_LineScan_QC_PT.pdf`
- **User manual (English):** `resources/Manual_LAMplus_LineScan_QC_EN.pdf`
- **Video tutorial (Portuguese):** `resources/LAMplus_Tutorial_PT.mp4`
- **Video tutorial (English):** `resources/LAMplus_Tutorial_EN.mp4`

The videos include embedded captions. Separate subtitle files are not required.

## Workflow

1. **Add sections:** register a unique section ID and upload the Avaatech TXT/CSV file. The matching Line Scan image is optional for numerical processing.
2. **Sections & QC:** set Real Top, Real Base, TXT Local Origin, Crop Top and Crop Base. Register manual QC intervals with a reason and action.
3. **Composite:** assemble sections using physical geometry, inspect QC/CLEAN counts and profiles, and review gaps or overlaps.
4. **Export:** prepare and download composite QC TXT, composite CLEAN TXT, processing report TXT, and the ZIP package.

## QC semantics

- `Flag 0`: not manually flagged.
- `Flag 1`: inside a manually flagged QC interval.
- `EXCLUDE`: flagged measurements are removed from CLEAN.
- `MARK`: flagged measurements remain in CLEAN and are highlighted for traceability.
- QC output retains the cropped measurements and QC traceability fields.

## Scientific safeguards

The application does not interpolate, fill physical gaps, smooth, automatically detect cracks, or silently modify the original RGB/CIELAB measurements. QC decisions are manual. Physical overlaps block export until section geometry is corrected.

## Requirements

- Windows 10/11 for the supplied launcher and installer.
- Python 3.12 (installed by the user or available to the installer, depending on package configuration).
- Avaatech color TXT/CSV files with `Position[mm]`, `Red`, `Green`, `Blue`, `l*`, `a*`, and `b*` fields.

## Version

**v1.2.0** — bilingual interface refinements, sidebar logo, and integrated manuals/tutorials. See [CHANGELOG.md](CHANGELOG.md).

## Citation and license

See `CITATION.cff` and `LICENSE`.
