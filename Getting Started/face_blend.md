# Face Blend Feature

`FaceBlendFeature` creates a blend in the active NX work part. Select NXOpenKit
face, edge, curve and point wrappers from your model. Dimensions use the part's
units. Numeric values and NX expression strings are accepted for radius and
section dimensions.

## Two faces, three faces and edges

```python
from nxopenkit import FaceBlendFeature, Part

first = Part.get_faces("FIRST_FACE*")
second = Part.get_faces("SECOND_FACE*")
with FaceBlendFeature.create_by_faces(first, second, radius=3,
                                      reverse_first=True, reverse_second=True) as blend:
    feature = blend.commit_feature()
```

For three-face blends, provide the middle face set between the first and second
sets. Each argument is a nonempty list of faces.

```python
with FaceBlendFeature.create_by_three_faces(first, middle, second, radius=3) as blend:
    feature = blend.commit_feature()
```

To define the blend from an edge chain, use
`FaceBlendFeature.create_by_edges(edges, radius=3)`. It also accepts
`reverse_first` and `reverse_second` when NX needs reversed face directions.

Provide face sets and normal directions when creating the blend.
Three-face blends also accept `reverse_third`. Create a new builder to
change the defining selections.

## Construction and section

Use `cross_section()` to configure the Cross Section group. Omitted options
retain their current values, except for boolean defaults such as `auto_ellipse`.

```python
with FaceBlendFeature.create_by_faces(first, second, radius=3) as blend:
    blend.cross_section(orientation=FaceBlendFeature.Type.SWEPT,
                        shape=FaceBlendFeature.Section.CIRCULAR,
                        start_radius=3, end_radius=5, law=FaceBlendFeature.Law.CUBIC,
                        spine_edges=spine_edges, spine_help_point=help_location)
    feature = blend.commit_feature()
```

For a constant circular section, pass `radius=3`. For a variable radius,
pass `start_radius` and `end_radius`. The radius method is inferred from
these arguments. You can also specify `radius_method` using
`FaceBlendFeature.RadiusMethod.CONSTANT`, `VARIABLE` or `TANGENCY`.
`spine_help_point` is a `Point3d`.

Width methods are `Width.NATURALLY_VARYING`, `Width.FORCED_CONSTANT` and
`Width.TWO_CONSTRAINT_CURVES`. For two constraint curves, pass
`constraints=(first_curves, second_curves)`. For circular tangency, pass
`tangency=edges_or_curves` or `tangent_surface=face`.

```python
with FaceBlendFeature.create_by_faces(first, second, radius=3) as blend:
    blend.cross_section(start_radius=3, end_radius=5, law=FaceBlendFeature.Law.CUBIC)
    feature = blend.commit_feature()
```

For conic and curvature-continuous sections, specify offsets and optional
shape parameters. Available sections are `CONIC`, `CONIC_SYMMETRIC`,
`CURVATURE_SYMMETRIC` and `CURVATURE_ASYMMETRIC`.

```python
with FaceBlendFeature.create_by_faces(first, second, radius=3) as blend:
    blend.cross_section(shape=FaceBlendFeature.Section.CONIC, first_offset=3,
                        second_offset=4, rho=0.5,
                        quantity_laws={FaceBlendFeature.Quantity.FIRST_OFFSET: (3, 5)})
    feature = blend.commit_feature()
```

The available law quantities are `FIRST_OFFSET`, `SECOND_OFFSET`, `RHO`,
`DEPTH` and `SHAPE_SKEW`. Set `rho_type=FaceBlendFeature.Rho.RELATIVE` to
use relative rho. NX checks which section parameters are valid for the chosen
section and geometry.

For advanced symmetric conics, choose a `conic_method` from
`FaceBlendFeature.ConicMethod`. Set `auto_ellipse=True` to calculate rho
automatically. For circular tangency control, pass
`radius_method=FaceBlendFeature.RadiusMethod.TANGENCY` and the tangency geometry
to `cross_section()`.

## Limits and settings

```python
with FaceBlendFeature.create_by_faces(first, second, radius=3) as blend:
    blend.settings(tolerance=0.01, blend_across_tangent_edges=True,
                   blend_across_sharp_edges=False, remove_self_intersections=True)
    blend.width_limits(sharp_curves=sharp_edges, sharp_location=FaceBlendFeature.Wall.FIRST,
                       tangent_curves=tangent_edges, tangent_location=FaceBlendFeature.Wall.SECOND)
    blend.trim(trim_blend=FaceBlendFeature.Trim.ALL, trim_body=True, sew=True,
               length_limits={"start_faces": start_faces, "end_faces": end_faces, "reverse_end": True})
    feature = blend.commit_feature()
```

`width_limits()` accepts sharp and tangent curves and their locations on
the first or second wall. `trim()` accepts `trim_blend`, `trim_body`,
`sew`, `trim_long_input_faces` and an optional `length_limits` mapping.
The mapping accepts `start_faces`, `end_faces`, `start_point`, `end_point`,
`start_plane`, `end_plane`, `reverse_start`, `reverse_end`, `start_cap`
and `end_cap`. Each end can
use faces, a point or a plane. Supply both planes as `(Point3d, Vector3d)`
pairs. `reverse_start` and `reverse_end` reverse face or plane directions.
`start_cap` and `end_cap` control capping.

The settings group also accepts `overflow`,
`isoparameter_oriented`, `propagation_angle` and the
NX-specific projection flags. The previous argument names remain supported.
The NX face-blend builder exposes propagation past sharp edges. A separate
Terminate at Sharp Edge switch is not exposed by this wrapper.

Trimming options are `ALL`, `SHORT`, `LONG` and `NONE`. The original
`settings(trim=..., trim_input_faces=..., sew=...)` remains available.

Face normal directions depend on the model and the intended side of the
blend. If NX reports that the normal directions do not work with the blend
size, check `reverse_first` and `reverse_second` in the NX preview and
provide them to `create_by_faces()` or `create_by_three_faces()`.
The block tests reverse both directions for their convex corner.

Use `trim(length_limits={"start_point": point, "end_point": point})` for
point limits and `help_point(point)` to choose a solution. These points are
NXOpenKit `Point` wrappers.

Use `cross_section(constraints=(first_curves, second_curves))` for two
constraint curves. For circular tangency, use
`cross_section(tangency=edges_or_curves, tangent_surface=face)`.
For coincident edges in a cliff blend, use `width_limits(sharp_curves=edges)`.
For plane limits, pass `start_plane=(origin, normal)` and
`end_plane=(origin, normal)` in the `length_limits` mapping, using
`Point3d` origins and `Vector3d` normals.
Boolean options in each group default to `False`. Calling a group applies
those defaults to its boolean settings. Check the desired flags when calling
`settings()` or `trim()`.

## Argument types

The grouped methods and individual methods include Python type hints. Use the
enums exposed on `FaceBlendFeature` for choices such as `Section`, `Type`,
`Width`, `RadiusMethod`, `Trim`, `Overflow` and `Wall`.
Boolean options accept `True` or `False` and default to `False`.
For example, `settings(sew=False)` disables sewing. The
`blend_across_tangent_edges` and `blend_across_sharp_edges` aliases enable
the corresponding `add_tangent_faces` and `propagate_past_sharp_edges`
flags when either name is `True`.

Radius and conic values accept numbers or NX expression strings. Face
selections use sequences of `Face` wrappers, and curve selections use
sequences of `Edge` or `Curve` wrappers. Plane limits use
`(Point3d, Vector3d)` pairs. The `length_limits` mapping accepted by
`trim()` uses the keys listed under Limits and settings.

## Cleanup

`commit_feature()` returns a `Feature` wrapper and releases the builder.
The context manager also releases an uncommitted builder. NX determines
whether the selected geometry and option combination can be blended.


## Feature naming

A newly committed feature receives an available name such as `FACE_BLEND_001`
and a persistent UUID stored in its `NXOPENKIT_ID` string attribute.

Call `naming()` on the committed `Feature` to name it and all its output entities.

```python
feature = builder.commit_feature().naming("TRANSITION_BLEND")
print(feature.name)
```

Associated bodies, faces, edges and other outputs receive names based on the
feature name. Existing names are replaced and existing IDs are preserved.
Duplicate feature names fail without removing the committed feature.

See [automatic feature naming](feature_overview.md#automatic-feature-naming)
for available naming options.

## Existing feature inspection and editing

Use the shared [feature inspection and editing API](feature_overview.md#inspect-and-edit-existing-features) to read the existing feature's expressions and supported settings as JSON, validate a partial patch, preview and commit changes. Use the inspected expression names and schema to determine which values are editable.
