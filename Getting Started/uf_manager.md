[✏️ Edit this page](https://github.com/shashikushwaha/nxopenkit-docs/blob/main/Getting%20Started/uf_manager.md)

# UF Manager

`UFManager` provides convenience methods for commonly used NX UF session operations. UF is a lower-level API for querying geometry, creating or deleting objects, changing display settings, opening UI windows, and working with coordinate systems and views.

Use `UFManager` when NXOpenKit does not expose the operation you need directly. It accepts NX object tags or UF structures in many methods and returns raw UF values unless NXOpenKit provides a wrapper.

## Imports

```python
from nxopenkit import UFManager, Part
```

All `UFManager` methods are static, so you can call them without constructing an instance.

## Working with Object Tags

NXOpenKit wrappers expose an NX object through `to_nx` and the numeric tag through `tag`.

```python
body = Part.get_bodies("BODY_01")[0]
body_tag = body.tag

name = UFManager.ask_object_name(body_tag)
object_type, object_subtype = UFManager.ask_object_type_and_subtype(body_tag)
status = UFManager.ask_object_status(body_tag)

print(name)
print(object_type, object_subtype)
print(status)
```

### Rename or Blank an Object

Use `set_object_name()` to assign a name and `set_object_blank_status()` to change the object's blank/display status.

```python
from nxopenkit import UFManager

body = Part.get_bodies("BODY_01")[0]
UFManager.set_object_name(body.tag, "MAIN_BODY")
```

Blank status constants are NX UF constants:

```python
import NXOpen

UFManager.set_object_blank_status(
    body.tag,
    NXOpen.UF.UFConstants.UF_OBJ_NOT_BLANKED,
)
```

Use `delete_object()` only when the caller is certain that the NX object should be removed:

```python
line_tag = UFManager.create_line(line_coords)
UFManager.delete_object(line_tag)
```

## Body, Face, and Edge Queries

The Modeling methods accept NX object tags and return lower-level UF data.

```python
body = Part.get_bodies("BODY_01")[0]

body_type = UFManager.ask_body_type(body.tag)
face_tags = UFManager.ask_body_faces(body.tag)
edge_tags = UFManager.ask_body_edges(body.tag)

print(body_type)
print(face_tags)
print(edge_tags)
```

You can use an NX body face or edge to ask for related geometry:

```python
face_tag = face_tags[0]

face_edges = UFManager.ask_face_edges(face_tag)
face_body = UFManager.ask_face_body(face_tag)
face_type = UFManager.ask_face_type(face_tag)
face_data = UFManager.ask_face_data(face_tag)

print(face_edges)
print(face_body)
print(face_type)
print(face_data)
```

For an edge:

```python
edge_tag = edge_tags[0]

edge_vertices = UFManager.ask_edge_vertices(edge_tag)
adjacent_faces = UFManager.ask_edge_faces(edge_tag)
edge_type = UFManager.ask_edge_type(edge_tag)

print(edge_vertices)
print(adjacent_faces)
print(edge_type)
```

## Point Containment

Use `ask_point_containment()` to ask NX whether a coordinate point is contained in a body.

```python
body = Part.get_bodies("BODY_01")[0]
point = [0.0, 0.0, 0.0]

containment = UFManager.ask_point_containment(point, body.tag)
print(containment)
```

The method accepts a point coordinate list and a body tag.

## Minimum Distance

Use `ask_minimum_distance()` for direct access to NX UF minimum-distance functionality:

```python
body = Part.get_bodies("BODY_01")[0]
face = body.get_faces()[0]

result = UFManager.ask_minimum_distance(
    body.tag,
    face.tag,
    0,
    [0.0, 0.0, 0.0],
    0,
    [0.0, 0.0, 0.0],
)

print(result)
```

The arguments are:

- `object1` — first NX object tag or point input.
- `object2` — second NX object tag or point input.
- `guess1_given` — `1` when a first-point guess is supplied, otherwise `0`.
- `guess1` — first object/point guess, or `[0.0, 0.0, 0.0]` when no point guess is supplied.
- `guess2_given` — `1` when a second-point guess is supplied, otherwise `0`.
- `guess2` — second object/point guess, or `[0.0, 0.0, 0.0]` when no point guess is supplied.

For an object-oriented NXOpenKit wrapper around minimum distance, prefer `Measurement.get_minimum_dist()`.

## Bounding Boxes

`UFManager` can return standard, coordinate-system-aligned, and exact bounding boxes.

```python
body = Part.get_bodies("BODY_01")[0]

bounding_box = UFManager.ask_bounding_box(body.tag)
print(bounding_box)
```

To align a bounding box with the active work coordinate system:

```python
wcs_tag = UFManager.ask_work_coordinate_system()

aligned_box = UFManager.ask_aligned_bounding_box(
    body.tag,
    wcs_tag,
    False,
)
exact_box = UFManager.ask_exact_bounding_box(body.tag, wcs_tag)

print(aligned_box)
print(exact_box)
```

## Curve Queries

Use the curve methods to inspect an NX curve or create UF curves.

```python
curve = Part.get_curves("CURVE_01")[0]

is_closed = UFManager.ask_curve_closed(curve.tag)
curve_properties = UFManager.ask_curve_properties(curve.tag, 0.5)

print(is_closed)
print(curve_properties)
```

Line, arc, and point data can be queried by tag:

```python
line_data = UFManager.ask_line_data(curve.tag)

point = Part.get_points("POINT_01")[0]
point_data = UFManager.ask_point_data(point.tag)

print(line_data)
print(point_data)
```

Use `ask_line_data()` for a line, `ask_arc_data()` for an arc, and `ask_point_data()` for a point.

### Create a Line

Create an `NXOpen.UF.Curve.Line` structure, then pass it to `create_line()`:

```python
import NXOpen

line = NXOpen.UF.Curve.Line()
line.StartPoint = [0.0, 0.0, 0.0]
line.EndPoint = [100.0, 0.0, 0.0]

line_tag = UFManager.create_line(line)
print(line_tag)
```

The returned value is an NX object tag. Delete it through `delete_object()` when it is no longer needed.

### Create an Arc

```python
wcs_tag = UFManager.ask_work_coordinate_system()
matrix_tag = UFManager.ask_matrix_of_object(wcs_tag)

arc = NXOpen.UF.Curve.Arc()
arc.ArcCenter = [0.0, 0.0, 0.0]
arc.StartAngle = 0.0
arc.EndAngle = 1.5707963267948966
arc.Radius = 50.0
arc.MatrixTag = matrix_tag

arc_tag = UFManager.create_arc(arc)
print(arc_tag)
```

UF arc creation requires a matrix tag that defines the arc coordinate system.

## Part and Coordinate System

Use `ask_part_units()` to query the active or specified part units:

```python
part = Part.work_part()
units = UFManager.ask_part_units(part.tag)
print(units)
```

Query or set the work coordinate system:

```python
wcs_tag = UFManager.ask_work_coordinate_system()
matrix_tag = UFManager.ask_matrix_of_object(wcs_tag)

print(wcs_tag)
print(matrix_tag)

UFManager.set_work_coordinate_system(wcs_tag)
```

## Listing Window

The UF listing window is useful for diagnostics and script output:

```python
UFManager.open_listing_window()
UFManager.write_listing_window("NXOpenKit UF message\n")

if UFManager.is_listing_window_open():
    print("Listing window is open")

UFManager.close_listing_window()
```

Close the window when the script finishes so it does not leave an unexpected UI state behind.

## Display Colors

Display color methods work through an NX color number and color model.

```python
import NXOpen

color_model = NXOpen.UF.UFConstants.UF_DISP_rgb_model

color_name, color_values = UFManager.ask_display_color(1, color_model)
print(color_name)
print(color_values)

UFManager.set_display_color(
    1,
    color_model,
    color_name,
    color_values,
)
```

## Views

Ask for the active work view and fit it to the requested fraction:

```python
view_tag = UFManager.ask_work_view()
UFManager.fit_view(view_tag, 0.8)
```

A fraction of `0.8` is typically used as a fit margin. The exact visual result may depend on the NX view configuration.

## Tag and Wrapper Safety

UF methods generally work with numeric tags rather than NXOpenKit wrapper objects. If you have a wrapper, pass its `tag` property:

```python
body = Part.get_bodies("BODY_01")[0]
UFManager.ask_body_type(body.tag)
```

Do not pass `body` or `body.to_nx` when the method specifically expects a UF object tag. Keeping wrapper objects and raw UF tags clearly separated helps prevent unexpected NX API errors.

## Related Pages

- [Working with Parts](working_with_parts.md)
- [Measurement](measurement.md)
