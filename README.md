# LAM+ LineScan QC

**Avaatech Line Scan color-data quality control and composite assembly.**

LAM+ LineScan QC is a local Streamlit application for organizing Avaatech Line Scan color data by core section, defining physical section geometry, applying user-defined crop limits and manual quality-control (QC) intervals, and assembling a composite depth sequence.

Developed at the **Laboratório de Análise Multiespectral e Inteligência Artificial para Sedimentos (LAM+), Universidade Federal Fluminense (UFF), Brazil**.

**Author:** Igor Martins Venancio Padilha de Oliveira  
**ORCID:** https://orcid.org/0000-0003-3118-4247

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25088967.svg)](https://doi.org/10.5281/zenodo.25088967)

**Cite this software:**  
Venancio, I. M. (2026). *LAM+ LineScan QC* (Version 1.0.0). Zenodo. https://doi.org/10.5281/zenodo.25088967

## Main capabilities

- Register multiple core sections and associate each Avaatech color TXT file with its corresponding Line Scan image (image optional for numerical processing).
- Define physical geometry using `Real Top`, `Real Base`, and `Local Origin`.
- Apply `Crop Top` and `Crop Base` in the local `Position[mm]` coordinate system.
- Register manual QC intervals and assign a reason.
- Inspect section images with crop/QC overlays and inspect color profiles.
- Build a composite sequence and review natural gaps and physical overlaps.
- Export composite QC and CLEAN TXT files, a processing report, and a ZIP containing section-level QC TXT files.

## Scientific/data handling principles

- `Flag 0`: measurement not marked as reduced quality; retained in QC and CLEAN.
- `Flag 1`: measurement within a user-defined QC interval; retained in QC and excluded from CLEAN.
- Original RGB and CIELAB values are preserved in the processing workflow.
- QC intervals are user-defined; the software does not automatically detect cracks or other disturbances.
- The software does not interpolate, smooth, replace, or fill missing/excluded measurements.
- Natural physical gaps are preserved; no synthetic measurements are inserted.
- Physical composite position is calculated as:

  `Composite Position = Real Top + (Local Position - Local Origin)`

- Crop and QC intervals use the local `Position[mm]` scale from the Avaatech TXT file.
- Physical overlaps must be reviewed; the application blocks export when overlaps are detected.

## Installation (Windows)

1. Extract the distribution ZIP to a permanent folder (do not run it from inside the ZIP).
2. Install Python 3.12 and make it available on `PATH`.
3. Run `Instalar_LAMplus.bat`.
4. Use the `LAM+ LineScan QC` desktop shortcut created by the installer.
5. If needed, run `Abrir_LAMplus.bat` from the application folder.

The application runs locally and opens in a web browser. Keep the terminal window open while the application is running.

## Run from source

```bash
python -m venv .venv
# Activate the environment, then:
python -m pip install -r requirements.txt
streamlit run app.py
```

## Input data

Avaatech color TXT exports with the measurement fields `Position[mm]`, `Red`, `Green`, `Blue`, `l*`, `a*`, and `b*` are expected. A matching Line Scan image can be attached for visual inspection. Supported image formats in the interface are PNG, JPG/JPEG, WEBP, TIF, and TIFF.

## Outputs

The application exports tab-delimited TXT files encoded as UTF-8 with BOM, a processing report, and a ZIP package of results. The export package contains composite QC, composite CLEAN, the processing report, and individual QC TXT files by section. It does not export XLSX spreadsheets or a composite PNG image.

## Documentation

- [`Manual_LAMplus_LineScan_QC.pdf`](Manual_LAMplus_LineScan_QC.pdf) — complete user manual.
- [`Guia_Rapido.md`](Guia_Rapido.md) — quick workflow.
- [`docs/SCIENTIFIC_METHOD.md`](docs/SCIENTIFIC_METHOD.md) — processing logic and assumptions.
- [`docs/RELEASE_CHECKLIST.md`](docs/RELEASE_CHECKLIST.md) — checks before public release.
- [`ZENODO_METADATA_DRAFT.txt`](ZENODO_METADATA_DRAFT.txt) — metadata draft for Zenodo.

## Citation

A formal citation will be available after the first Zenodo release and DOI assignment. Until then, cite the GitHub release and include the software version and access date.

## License

This software is distributed under the **MIT License**. See [`LICENSE`](LICENSE) for the complete license text.

## Contact

Igor Martins Venancio Padilha de Oliveira  
Laboratório de Análise Multiespectral e Inteligência Artificial para Sedimentos (LAM+), Universidade Federal Fluminense (UFF), Brazil  
ORCID: https://orcid.org/0000-0003-3118-4247
