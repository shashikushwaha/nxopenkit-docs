# STEP export

Use `ExportStepFeature` to export the displayed NX part. Select a required
`StepApplicationProtocol` of `AP203`, `AP214` or `AP242`.

```python
from nxopenkit import ExportStepFeature, StepApplicationProtocol

ExportStepFeature.export("part203.stp", StepApplicationProtocol.AP203)
ExportStepFeature.export("part214.stp", StepApplicationProtocol.AP214)
ExportStepFeature.export("part242.stp", StepApplicationProtocol.AP242, include_pmi=True)
```

For access to the active NX creator before exporting

```python
with ExportStepFeature("part.stp", StepApplicationProtocol.AP242) as export:
    creator = export.nx_builder
    export.commit()
```

The destination must end in .stp or .step and its parent directory must exist.
Existing files are rejected unless `overwrite=True` is supplied. An optional
`settings_file` specifies an existing NX translator definition file.

Solids, surfaces and curves are enabled. PMI is disabled by default and its
availability depends on the protocol, source part and translator. The creator
is released after commit or when leaving the context.

## Data export

Configure export data before committing. Unspecified options retain their
current values. The constructor enables solids, surfaces and curves and
sets PMI from `include_pmi`.

```python
with ExportStepFeature("part.stp", StepApplicationProtocol.AP242) as export:
    export.data_export(solids=True, surfaces=True, curves=False, pmi=True,
                       color_and_layers=True)
    export.advanced(author="Designer", bspline_tolerance=0.01)
    export.commit()
```

All `data_export` arguments are optional booleans.

- Geometry and objects: `solids`, `surfaces`, `curves`, `convergent_bodies`,
  `facet_bodies`, `tessellation`, `csys`, `structures`, `product_data`,
  `kinematic`, `material`.
- Annotations and attributes: `pmi`, `annotations`, `attributes`,
  `color_and_layers`, `system_attributes`, `user_defined_attributes`.
- Validation: `validation`, `geometric_validation`, `assembly_validation`,
  `pmi_validation`, `cloud_of_points`.

## Advanced

All `advanced` arguments are optional.

- Text: `author`, `authorization`, `company`, `description`, `layer_mask`,
  `kinematic_app`.
- Number: `bspline_tolerance` must be positive.
- Enums: `entity_names` uses `StepEntityNames` (LONG, SHORT),
  `geometry_type` uses `StepGeometryType` (PRECISE, TESSELLATED),
  `convergent_type` uses `StepConvergentType` (SPLIT, TESSELLATED),
  `reference_structure` uses `StepReferenceStructure` (BASIC, NESTED),
  and `coordinate_system` uses `StepCoordinateSystem` (ABSOLUTE, WCS).
- Booleans: `export_external_references`, `save_part`. Saving can modify
  the source part.

Available options depend on the selected protocol and NX translator.
Both methods return the exporter for chaining.
