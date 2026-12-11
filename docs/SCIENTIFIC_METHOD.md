# Scientific method and data handling

LAM+ LineScan QC is a data organization, manual quality-control, visualization, and composite assembly utility for Avaatech Line Scan color measurements. It does not infer sedimentary processes or apply automated scientific classification.

## Input data
The application reads the seven measurement fields: `Position[mm]`, `Red`, `Green`, `Blue`, `l*`, `a*`, and `b*`. The associated Line Scan image is optional for numerical processing and is used for visual inspection and manual interval definition.

## Coordinate handling
Each section is described by `Real Top`, `Real Base`, and `Local Origin`. Composite position is calculated as:

`Composite Position = Real Top + (Local Position - Local Origin)`

Crop limits and manual QC intervals are expressed in the local TXT `Position[mm]` coordinate system.

## Manual QC semantics
The user defines QC intervals and assigns a reason and action:
- `QC_Flag = 0`: not included in a manually flagged interval.
- `QC_Flag = 1`: included in a manually flagged interval.
- `QC_Action = MARK`: flagged measurements remain in CLEAN.
- `QC_Action = EXCLUDE`: flagged measurements are excluded from CLEAN.

All cropped measurements are retained in the QC output. The CLEAN output excludes only `QC_Action = EXCLUDE`. The default action for new and legacy intervals is `EXCLUDE`.

## Data integrity
Original RGB and CIELAB values are preserved. No interpolation, smoothing, automatic crack detection, replacement, or synthetic measurement generation is performed. Excluded intervals and natural physical gaps remain gaps in the CLEAN profile. Physical overlaps are reported and block export.

## Interpretation
QC interval selection and the choice between MARK and EXCLUDE are user decisions. The application records these decisions but does not determine whether a feature is scientifically invalid. Users remain responsible for reviewing image/data alignment, geometry, interval placement, and scientific suitability.
