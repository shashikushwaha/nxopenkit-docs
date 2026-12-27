# Model definitions and automation

`ModelDefinition` validates and creates ordered JSON-compatible recipes in the
active work part. Creation is undoable as a group. The part must use the recipe's
units. Creating a model does not save the part.

```python
from nxopenkit import ModelDefinition

recipe = {
    "part_name": "PISTON",
    "units": "mm",
    "parameters": {"diameter": 84.6, "height": 74},
    "features": [
        {"id": "CROWN_SKETCH", "type": "sketch", "plane": "XY",
         "geometry": [{"id": "OUTER_CIRCLE", "type": "circle",
                       "center": [0, 0, 0], "radius": "diameter / 2"}]},
        {"id": "PISTON_BLANK", "type": "extrude", "profile": ["OUTER_CIRCLE"],
         "start": "-height", "end": 0, "boolean": "Create",
         "verify": {"body_count": 1, "volume": "pi * diameter ** 2 / 4 * height"}}
    ]
}
ModelDefinition.validate(recipe)       # No NX changes
result = ModelDefinition.create(recipe) # Active work part
saved_recipe = ModelDefinition.export() # Stored as part attributes
ModelDefinition.update_parameters({"height": 80})
```

Save the part separately to retain its recipe and IDs across sessions.
`part_name` is descriptive metadata. Supported units are `mm` and `in`.
Coordinates are world coordinates on the specified XY, YZ or ZX plane.
An optional sketch origin sets the plane offset. Sketch geometry supports
`line` (start/end), `circle` (center/radius), `arc` (center/radius/start_angle/
end_angle) and `spline` (points). Set `validate_profile` on a sketch to check
its closed profile using sampled curves.
Sketch arc angles are in radians. Revolve limits use NX angle expressions.

Features can be `block` (origin, length, width, height), `extrude` (profile,
start, end, direction), `revolve` (profile, axis_point, axis, start, end),
`hole` (target, positions, diameter, optional depth), or `edge_blend`
(target, radius, edges). A target names an earlier solid feature. An edge
selector uses length and/or adjacent_face_types and must match exactly one
edge. Extrude supports Create, Unite, Subtract and Intersect. Non-create
operations require a `targets` list of earlier solid feature IDs.
Profile references name earlier sketch curves. Optional `verify` fields are
body_count, volume, area, face_count and edge_count.

Expressions support arithmetic, named parameters and pi. Parameters default to
length units. Set `parameter_units` to a mapping of names to `length`, `angle`
or `scalar` when needed. Numeric expressions in feature limits and sketch
circle/arc radii are linked to NX expressions. Other coordinates are evaluated
at creation and do not automatically move when parameters change. Verification
expectations are reevaluated on update.

`history()` inspects native features, expressions, parents, bodies and available
builder property snapshots. Unsupported inspectors or failed snapshots include
an `inspection_error` entry.
`export()` returns the last recorded recipe, which can be passed to
`create()` in a compatible work part. Native history alone cannot replay
arbitrary manually created features. Creating with `record=True` replaces the
stored recipe. Existing geometry remains in the part. IDs must be unique.

## Part inspection

```python
from nxopenkit import Part
part = Part.work_part()
records = part.name_all_entities(prefix="PISTON", preserve_existing=True,
                                 ensure_unique=True)
report = part.validate_entity_names()
entity = part.find_entity(persistent_id=records[0]["id"])
inventory = part.entity_inventory()
part.fit_view()
# Capture to a new PNG path when NX is displaying the part.
```

Names and NXOPENKIT_ID attributes are stored on NX objects. Name assignment
can affect shared topology. Use `rename_entities_bulk` to rename by ID.
Bodies support `find_faces` and `find_edges` with geometric filters.
Use `capture_image` for a new PNG and `Component.constrain_to` for assembly
occurrence constraints. Save the part to retain changes.

## MCP

The corresponding tools include `validate_model_json`, `create_model_from_json`,
`export_model_to_json`, `export_model_history`, `update_model_from_json`,
`execute_model_commands`, `name_all_entities`, `rename_entities_bulk`,
`validate_entity_names`, `export_entity_inventory`, `resolve_persistent_entity`,
`constrain_components`, `fit_model_view` and `capture_model_image`.
Screenshot paths must be under an approved bridge file root.
The single-feature creation tools return structured feature and body records
with session object IDs and persistent IDs. Model recipes return persistent
IDs in their feature records. Clients that previously parsed creation messages
should read the structured result fields.

For transaction commands, an earlier result can be referenced with
`{"$result": "F1", "path": ["feature"]}` when the command returned a feature
handle. Model commands can also use `$ID` within a single recipe.
Transactions roll back NX changes when a command or check fails. A timeout
can leave the outcome unknown. Check operation status before retrying.

Install the updated toolkit and restart the MCP server. The
`restart_nxopenkit_bridge` tool restarts batch mode. For an interactive bridge,
it stops the bridge and reports the journal path. Use a fresh NX Python session
after updating the package, then play the updated journal using Alt+F8. An
existing Python session may retain previously imported modules. Check
`nx_bridge_diagnostics` for the bridge revision and loaded package path.
NX requires a compatible interpreter and valid Siemens license.
