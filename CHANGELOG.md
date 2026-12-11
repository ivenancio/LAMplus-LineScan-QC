# Changelog

## v1.1.0 — 2026-12-11 (prepared release)

Incremental improvements to the v1.0.0 release.

### Added and improved
- Added an explicit action for each manual QC interval: `MARK` or `EXCLUDE`.
- `MARK` keeps flagged measurements in the CLEAN profile and CLEAN export.
- `EXCLUDE` removes flagged measurements from the CLEAN profile and CLEAN export.
- QC output retains all cropped measurements and records the flag, reason, and action.
- Added clearer reporting of flagged and excluded measurements.
- Refined CIELAB and RGB profile presentation while retaining the dark interactive Plotly style.
- Improved manual QC interval editing and confirmation workflow.

### Scientific/data-handling behavior
- No automatic crack detection.
- No interpolation, smoothing, or synthetic measurements.
- Original RGB and CIELAB values are preserved.
- Natural physical gaps remain gaps.
- Legacy intervals without an explicit action default to `EXCLUDE`.

### Validation
- The application package was tested by the user on their Windows environment.
- This prepared source package received a Python syntax compilation check. This does not replace the user's runtime test.
