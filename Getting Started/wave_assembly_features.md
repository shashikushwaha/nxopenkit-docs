# WAVE links and assembly operations

## Insert a component

`AssembleFeature` stages NX's Add Component operation. Its `commit_feature()`
returns a `Component` occurrence. NX does not create a modeling Feature for
this operation. The part identifier can be a path or an identifier accepted by
the current NX installation.

```python
from nxopenkit import AssembleFeature, Point3d

with AssembleFeature.create_by_part("C:/parts/bracket.prt", Point3d(10, 20, 30), "BRACKET") as builder:
    component = builder.settings(reference_set="Entire Part", layer=0).commit_feature()
```

The origin uses work-part length units. An optional `orientation` coordinate
system supplies the axes; its origin is ignored. Layer 0 uses the work layer,
-1 uses the original layer, and 1–256 selects a layer. NX assembly permissions
and load status govern insertion. The assembly is not saved automatically.
NX's insertion API has no persistent builder, so `AssembleFeature` has no
`nx_builder` escape hatch.

## Link geometry

`WaveLinkFeature` supports body, face, curve, point and datum links through
`create_by_bodies`, `create_by_faces`, `create_by_curves`,
`create_by_points` and `create_by_datums`. Datums can be axes or planes.
For interpart links, pass the source component and geometry occurrences from
that component. For work-part geometry, omit `source`.

```python
from nxopenkit import WaveLinkFeature

face_occurrence = component.find_occurrence(prototype_face)
with WaveLinkFeature.create_by_faces([face_occurrence], source=component) as builder:
    feature = builder.settings(associative=True).commit_feature()
```

Check that `find_occurrence` returned a face before linking. Optional settings
control associativity, position independence, timestamp, copied groups and
threads, and source blanking. NX determines which options apply to each link
type. `nx_builder` exposes the active native WAVE builder.

## Assembly cut

`AssemblyCutFeature.create_by_bodies(target, tools, context=component)` creates
an assembly cut using the supplied body occurrences and optional assembly
context. Use `settings(hide_tools=True)` to hide tool bodies. Commit with
`commit_feature()` to obtain a Feature. Select the correct target occurrence
and context carefully because assembly cuts can affect component geometry.
Use a disposable assembly when exploring the operation.

All operations require a compatible NX environment and applicable Siemens
licenses. NX may reject unavailable reference sets, incompatible selections or
unsupported settings at commit time.
