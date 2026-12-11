# Release checklist — v1.1.0

## Application and package
- [x] Build 08 runtime tested by the user on Windows.
- [x] QC interval action supports MARK and EXCLUDE.
- [x] QC retains all cropped measurements.
- [x] CLEAN excludes only EXCLUDE intervals.
- [x] Natural gaps remain unfilled; overlaps block export.
- [x] Python syntax compilation checked for the prepared app source.
- [ ] Upload the prepared `app.py` to the GitHub repository.
- [ ] Verify the uploaded repository files and release archive match.

## Documentation
- [x] README (English and Portuguese) updated for MARK/EXCLUDE semantics.
- [x] Quick guide and scientific method updated.
- [x] Changelog prepared.
- [x] Zenodo concept DOI recorded as 10.5281/zenodo.25088966.
- [ ] Review the PDF manual against the v1.1.0 interface before including it in the final release.

## Publication
- [ ] Publish GitHub Release v1.1.0 after repository source is synchronized.
- [ ] Create a new version from the existing Zenodo record.
- [ ] Confirm the new version-specific DOI and the unchanged concept DOI.
- [ ] Add the version-specific DOI to the citation metadata and release notes.
