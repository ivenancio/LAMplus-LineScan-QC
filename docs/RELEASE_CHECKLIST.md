# Release checklist — v1.3.0

## Application and persistence
- [x] Project folders created under the user's Documents directory.
- [x] Original TXT and optional image copied once at section import.
- [x] Section-level save is explicit and occurs on finalization, not on every edit.
- [x] Manifest uses atomic replacement and keeps the previous valid manifest as `.bak`.
- [x] Last opened project is restored on startup.
- [x] TXT parsing and image loading are deferred until needed to reduce startup time and memory use.
- [x] Composite generation is blocked while any section is not finalized.
- [x] Python syntax compilation passed.
- [x] Synthetic persistence round-trip test passed (create, import, finalize, reopen, lazy-load, QC).
- [ ] Run full Streamlit UI test on Windows 10/11.
- [ ] Test with representative large Avaatech TXT files and high-resolution TIFF images.
- [ ] Verify recovery after forced process termination at each save boundary.
- [ ] Confirm project folder permissions on the laboratory computers.

## Documentation and release
- [x] README (English and Portuguese) updated.
- [x] Quick guide updated.
- [x] Project and autosave documentation added.
- [ ] Review PDF manuals against the v1.3.0 interface.
- [ ] Synchronize the source with GitHub and publish the v1.3.0 release.
- [ ] Create a new version from the existing Zenodo record.
- [ ] Confirm the version-specific DOI and update `CITATION.cff`.
