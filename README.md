<p align="center">
  <img src="./lamplus_logo_github.png" width="130" alt="LAM+ LineScan QC">
</p>

<h1 align="center">LAM+ LineScan QC</h1>

<p align="center">
  <strong>Avaatech Line Scan color-data quality control and composite assembly.</strong>
</p>

<p align="center">
  <a href="https://doi.org/10.5281/zenodo.25390136">
    <img src="https://zenodo.org/badge/DOI/10.5281/zenodo.25390136.svg" alt="DOI">
  </a>
  <img src="https://img.shields.io/badge/version-1.3.0-blue.svg" alt="Version">
  <img src="https://img.shields.io/badge/Python-3.12-blue.svg?logo=python" alt="Python">
  <img src="https://img.shields.io/badge/Streamlit-FF4B4B.svg?logo=streamlit&logoColor=white" alt="Streamlit">
  <img src="https://img.shields.io/badge/License-MIT-green.svg" alt="MIT License">
</p>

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

## Projects and saving

1. In the sidebar, enter the project ID and core ID, then click **Create / open project**.
2. The project is created under `Documents/LAMplus_Projects/<Project>_<Core>`.
3. When a section is imported, its original TXT and optional image are copied to the project folder once.
4. After editing geometry, Crop, and QC intervals, click **Finalize section and save**. This is the section autosave point.
5. The last opened project is restored automatically on the next launch. You can also close a project and reopen it from the sidebar. The complete project-copy action creates a portable ZIP with the manifest and original source files.

Saving uses a small JSON manifest, atomic writes, and a backup of the previous valid state. Images are not recopied on every save and are loaded on demand in the preview. If the computer shuts down before the current section is finalized, its pending edits may be lost; previously finalized sections and imported source files remain saved.

## Workflow

1. **Project:** create or open a project before registering sections.
2. **Add sections:** register a unique section ID and upload the Avaatech TXT/CSV file. The matching Line Scan image is optional for numerical processing.
3. **Sections & QC:** set Real Top, Real Base, TXT Local Origin, Crop Top and Crop Base. Register manual QC intervals and finalize the section to save.
4. **Composite:** only finalized sections can be assembled. After reopening a project, rebuild the Composite from the saved sections.
5. **Export:** prepare and download composite QC TXT, composite CLEAN TXT, processing report TXT, and the ZIP package. The sidebar can also download a complete ZIP copy of the project.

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

**v1.3.0** — local project management, finalized-section autosave, and project recovery. See [CHANGELOG.md](CHANGELOG.md).

## Citation and license

See `CITATION.cff` and `LICENSE`.
