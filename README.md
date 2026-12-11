# LAM+ LineScan QC

**Avaatech Line Scan color-data quality control and composite assembly.**

LAM+ LineScan QC is a local Streamlit application for organizing Avaatech Line Scan color data by core section, defining physical section geometry, applying user-defined crop limits and manual quality-control (QC) intervals, and assembling a composite depth sequence.

Developed at the **Laboratório de Análise Multiespectral e Inteligência Artificial para Sedimentos (LAM+), Universidade Federal Fluminense (UFF), Brazil**.

**Author:** Igor Martins Venancio Padilha de Oliveira  
**ORCID:** https://orcid.org/0000-0003-3118-4247

## Version 1.1.0

This release provides incremental refinements to the original v1.0.0 workflow, including improved visualization and manual QC interval handling. It does not introduce automated QC or new scientific transformations.

## Main capabilities

- Register multiple core sections and associate each Avaatech color TXT file with its corresponding Line Scan image (image optional for numerical processing).
- Define physical geometry using `Real Top`, `Real Base`, and `Local Origin`.
- Apply `Crop Top` and `Crop Base` in the local `Position[mm]` coordinate system.
- Register manual QC intervals with a reason and an explicit action.
- Inspect section images with crop/QC overlays and inspect CIELAB or RGB color profiles.
- Build a composite sequence and review natural gaps and physical overlaps.
- Export composite QC and CLEAN TXT files, a processing report, and a ZIP containing section-level QC TXT files.

## QC flags and CLEAN actions

- `QC_Flag = 0`: measurement is not included in a manually flagged QC interval.
- `QC_Flag = 1`: measurement belongs to a manually defined QC interval. It remains in the QC output.
- `QC_Action = MARK`: the interval is flagged for review, but its measurements remain visible in the CLEAN profile and are retained in the CLEAN output.
- `QC_Action = EXCLUDE`: the interval is flagged and its measurements are excluded from the CLEAN profile and CLEAN output.
- The default action for a new or legacy interval is `EXCLUDE`.

The QC output preserves all cropped measurements, including flagged measurements, and records the QC flag, reason, and action. The CLEAN output excludes only measurements assigned `QC_Action = EXCLUDE`. Therefore, a `Flag 1` measurement is not necessarily excluded from CLEAN.

## Scientific and data-handling principles

- Original RGB and CIELAB values are preserved.
- QC intervals are defined manually; the software does not automatically detect cracks or other disturbances.
- The software does not interpolate, smooth, replace, or fill missing/excluded measurements.
- Natural physical gaps are preserved; no synthetic measurements are inserted.
- Physical composite position is calculated as:

  `Composite Position = Real Top + (Local Position - Local Origin)`

- Crop and QC intervals use the local `Position[mm]` coordinate system.
- Physical overlaps block export until they are resolved.

## Installation (Windows)

1. Extract the ZIP package to a permanent folder.
2. Install Python 3.12 and make it available on `PATH`.
3. Run `Instalar_LAMplus.bat`.
4. Open the application using the `LAM+ LineScan QC` desktop shortcut.
5. If needed, run `Abrir_LAMplus.bat` from the installation folder.

## Citation

Please cite the specific software version used in your work.

**Version 1.1.0 DOI:** https://doi.org/10.5281/zenodo.25097132

**Concept DOI (all versions):** https://doi.org/10.5281/zenodo.25088966

The version-specific DOI identifies this release, while the Concept DOI provides access to the latest version of LAM+ LineScan QC.

Repository: https://github.com/ivenancio/LAMplus-LineScan-QC

## License

MIT License. See [LICENSE](LICENSE).
