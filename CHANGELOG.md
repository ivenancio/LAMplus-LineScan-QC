# Changelog

## v1.3.0 — Local projects and section-level autosave

- Added local project creation and reopening from the sidebar.
- Added project recovery on startup using the last opened project pointer.
- Added a sidebar download for the projects and autosave guide.
- Added on-demand download of a complete portable project ZIP.
- Copies each imported original TXT and optional Line Scan image into the project folder once.
- Added explicit **Finalize section and save** action; geometry and QC edits remain in memory until the section is finalized.
- Persists finalized section metadata and QC intervals in a compact JSON manifest.
- Uses atomic file replacement and keeps the previous manifest as a backup.
- Loads saved TXT data when reopening a project and loads Line Scan images only when their section preview is opened.
- Requires all sections to be finalized before generating the Composite; the Composite can be rebuilt from the saved sections after reopening.
- Keeps the scientific processing workflow unchanged: manual QC, original measurements, physical gaps, and no interpolation or automatic crack detection.

## v1.2.0 — Interface, language consistency and user resources

- Added the LAM+ logo to the persistent sidebar.
- Added sidebar downloads for the Portuguese and English user manuals.
- Added sidebar downloads for the Portuguese and English tutorial videos.
- Expanded bilingual UI coverage for geometry, crop, manual QC, composite, export, validation, status messages, table headers, and profile annotations.
- Localized QC reason labels while preserving the stable stored reason codes.
- Updated the user manuals to document the v1.1.x workflow, including MARK/EXCLUDE behavior, physical geometry, Crop, Composite, and TXT/ZIP export.
- Added the approved, discreet Portuguese and English scientific-humor messages for processing, export, and export completion; the Windows installer displays a randomly selected Portuguese installation-completion message.
- Preserved the existing scientific workflow: manual QC, original measurements, physical gaps, and no interpolation or automatic crack detection.

This is an incremental usability and documentation release. It does not introduce a new scientific processing method.
