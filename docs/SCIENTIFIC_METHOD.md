# Scientific method and processing logic

## Purpose and inputs
LAM+ LineScan QC organizes Avaatech Line Scan color measurements from multiple sediment-core sections, applies user-defined crop and manual QC intervals, and maps retained measurements to a physical composite depth coordinate. The input TXT is expected to contain the fields `Position[mm]`, `Red`, `Green`, `Blue`, `l*`, `a*`, and `b*`. A matching image (PNG, JPG/JPEG, WEBP, TIF, TIFF) may be associated with each section.

## Coordinate conventions
`Position[mm]` is the local coordinate in the instrument TXT. `Local Origin` identifies the local coordinate origin used to align the section with its physical position.

`Composite_Position_mm = Real_Top_mm + (Position[mm] - Local_Origin_mm)`

Crop limits and manual QC intervals are expressed in local `Position[mm]`. `Real Top` and `Real Base` describe physical section placement/extent.

## Crop and QC
Only measurements with local `Position[mm]` between `Crop Top` and `Crop Base`, inclusive, are retained for subsequent QC/compositing. The operator defines QC intervals and a reason. Measurements in those intervals receive `QC_Flag = 1`; other retained measurements receive `QC_Flag = 0`.

QC output retains both flags. CLEAN output retains only `QC_Flag = 0`. The software does not automatically identify cracks or disturbances.

## Data preservation and gaps
Original RGB and CIELAB values are retained. The software does not interpolate, smooth, replace, or fill measurements. Natural gaps between physically positioned sections remain gaps; no synthetic observations are generated. Physical overlaps block export until the geometry is corrected.

## User responsibility
Users must verify file/image correspondence, local origin, physical top/base, crop boundaries, QC intervals, and composite geometry. Outputs should be checked before scientific interpretation or publication.
