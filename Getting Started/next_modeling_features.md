# Additional modeling features

Import feature classes from `nxopenkit`. Each factory returns a builder. Chain optional settings and finish with `commit_feature()`. Inputs are NXOpenKit wrappers. Lengths use the work part's units and angles use degrees unless the method specifies otherwise. A valid NX session and applicable Siemens licenses are required.

## Curve and surface operations

| Factory | Inputs and options |
| --- | --- |
| `IntersectionCurveFeature.create_by_faces(first, second)` | Two face lists; `settings(associative=True, tolerance=0.01)`. |
| `ProjectCurveFeature.create_by_faces(curves, faces)` | Curve and face lists; choose `project_normal()` or `project_along(direction)`. |
| `OffsetCurveFeature.create_by_distance(curves, distance)` | Curves and offset distance; `settings(copies=1, reverse=False, tolerance=0.01)`. |
| `CurveOnSurfaceFeature.create_by_points(face, points, periodic=False)` | Face and at least two Point3d values. |
| `HelixFeature.create_by_pitch_and_turns(coordinate_system, diameter, pitch, turns)` | Coordinate system and dimensions; `settings(left_hand=False, start_angle=0)`. |
| `BridgeCurveFeature.create_by_curves(start, end)` | Curves or edges; see bridge curve controls below. |
| `BridgeSurfaceFeature.create_by_edges(first, second)` | Two edges; `settings(reverse_first=False, reverse_second=False)`. |
| `VariableSweepFeature.create_by_sections(master, sections)` | Master curves and pairs of path percentages and ordered sketch expression strings. NX requires a master section from a Sketch on Path. Native commit has not been verified with such a sketch. |
| `MidSurfaceFeature.create_by_body(body)` | Automatically pairs opposing faces; `settings(ratio=0.5, hide_body=False)`. |

## Editing solids

| Factory | Inputs and options |
| --- | --- |
| `VariableOffsetFaceFeature.create_by_regions(face, regions)` | Face and pairs of Point3d and offset distance; `settings(reverse=False, offset_solid=True)`. Region selection needs further NX validation. |
| `ResizeHoleFeature.create_simple(faces, diameter, depth)` | Hole faces; `settings(depth_to_tip=False)`. NX must recognize the selected faces as a resizable hole. Parametric hole selection failed in the tested NX session. |
| `ResizeChamferFeature.create_symmetric(faces, offset)` | Use `asymmetric(first, second, flip=False)` or `offset_and_angle(offset, angle)` for other sizes. |
| `ReplaceBlendFeature.create_by_faces(faces, radius)` | Blend faces; `settings(inherit_radius=False, shape_match=False)`. |
| `MoveBodyFeature.create_by_direction(bodies, origin, vector, distance)` | Bodies, Point3d origin, Vector3d direction and distance. |
| `CopyFaceFeature.create_by_direction(faces, origin, vector, distance)` | Faces and translation; `paste(body)` selects a destination body. |
| `DeleteBodyFeature.create_by_bodies(bodies)` | Removes selected bodies on commit. `settings(patch_solution=False)` controls the NX patch option. Read it with `DeleteBodyFeature.get_properties(feature)["properties"]["settings"]["patch_solution"]`. |

## Example

```python
from nxopenkit import OffsetCurveFeature, ProjectCurveFeature

offset = OffsetCurveFeature.create_by_distance(curves, 3).settings(reverse=True).commit_feature()
projected = ProjectCurveFeature.create_by_faces(curves, faces).project_normal().commit_feature()
```

Use `nx_builder` during configuration for native options not yet wrapped. It is unavailable after commit or closure. NX can reject geometrically incompatible selections even when input types are valid.

## Bridge curve controls

```python
from nxopenkit import BridgeCurveFeature

B = BridgeCurveFeature
with B.create_by_curves(start_curve, end_curve) as builder:
    result = (builder
        .connectivity(B.Continuity.TANGENT, B.Continuity.CURVATURE,
                      start_curve_direction=B.CurveDirection.TANGENT,
                      end_face_direction=B.FaceDirection.ISO_U,
                      reverse_end=False)
        .shape_control(B.ShapeMethod.CONIC, rho=0.5)
        .settings(associative=True, tolerance=0.01)
        .commit_feature())
```

- `connectivity` sets each endpoint's G0, G1, G2 or G3 continuity, curve direction, face direction and reversal. Direction options apply to the corresponding section or face.
- `endpoint_directions(start=..., end=..., start_face=..., end_face=...)` accepts wrapped Direction and Face objects for explicit directions or perpendicular references.
- `constraint_faces([face, ...])` selects constraint faces.
- `radius_constraint(B.RadiusMethod.MINIMUM, radius=5)` or `PEAK` sets a radius in part units. Call `radius_constraint()` to disable it.
- `shape_control` accepts `CONIC` with `rho`, `DEPTH_SKEW` with `depth` and `skew`, `TANGENT_MAGNITUDE` with `start_magnitude` and `end_magnitude`, or `TEMPLATE_CURVE` with a wrapped `template`.
- `settings` controls associativity, fitting tolerance, advanced fitting and shape alignment.
- The original `continuity(start, end, associative=True)` remains available.

The active `nx_builder` is now an NX `BridgeCurveBuilderEx`. Code that accesses native builder properties directly must use the extended builder's properties. The wrapper's curve factory and continuity calls remain supported.

