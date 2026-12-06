[✏️ Edit this page](https://github.com/shashikushwaha/nxopenkit-docs/blob/main/Getting%20Started/measurement.md)

# Measurement

`Measurement` provides static methods for comparing NX geometry and finding minimum distances. It works with NXOpenKit objects derived from `TaggedObject`, as well as lightweight `Point3d` coordinates.

Before running these examples, open or create an NX part and make sure it is the active work part.

## Imports

```python
from nxopenkit import Measurement, Point3d, Part
```

The measurement methods are available directly on `Measurement`; you do not need to create a `Measurement` instance.

## Minimum Distance

Use `get_minimum_dist()` to measure the minimum distance between two objects or points.

```python
source_point = Point3d(0, 0, 0)
body = Part.get_bodies("BODY_01")[0]

result = Measurement.get_minimum_dist(source_point, body)

print(result.distance)
print(result.point_on_source)
print(result.point_on_destination)
```

Both arguments accept either a `TaggedObject` wrapper or a `Point3d`:

```python
source_point = Part.get_points("SOURCE_POINT")[0]
destination_point = Point3d(100, 60, 40)

result = Measurement.get_minimum_dist(source_point, destination_point)
```

The supported object combinations include points, curves, edges, faces, bodies, and other NXOpenKit tagged-object wrappers.

### `MinimumDistanceResult`

`get_minimum_dist()` returns a `MinimumDistanceResult` with these attributes:

- `distance` — the minimum distance as a Python `float`.
- `point_on_source` — the closest point on the source as a `Point3d`.
- `point_on_destination` — the closest point on the destination as a `Point3d`.

```python
result = Measurement.get_minimum_dist(source_point, destination_point)

print(f"Distance: {result.distance}")
print(f"Source point: {result.point_on_source.to_tuple()}")
print(f"Destination point: {result.point_on_destination.to_tuple()}")
```

## Find the Closest Object

Use `get_closest_object()` to find the closest candidate object relative to one source object or point.

```python
source = Part.get_points("SOURCE_POINT")[0]
candidates = Part.get_points("POINT_SET_01*")

result = Measurement.get_closest_object(source, candidates)

print(result.distance)
print(result.destination_object.name)
print(result.point_on_source)
print(result.point_on_destination)
```

You can also start from a coordinate:

```python
source = Point3d(0, 0, 0)
bodies = Part.get_bodies("BODY_*")

result = Measurement.get_closest_object(source, bodies)
print(result.destination_object.name)
```

The method evaluates every candidate and returns the candidate with the smallest measured distance. It skips a candidate when it is the same object as the source.

### `ClosestObjectResult`

`get_closest_object()` and `get_closest_pair()` return a `ClosestObjectResult`:

- `distance` — the smallest measured distance.
- `source_object` — the source object or `Point3d` passed to the method.
- `destination_object` — the closest candidate object.
- `point_on_source` — the closest point on the source.
- `point_on_destination` — the closest point on the destination.

```python
print(result.source_object)
print(result.destination_object)
print(result.point_on_source.to_tuple())
print(result.point_on_destination.to_tuple())
```

If no candidate can produce a valid result, `distance` is positive infinity and `destination_object`, `point_on_source`, and `point_on_destination` may be `None`.

## Find the Closest Pair

Use `get_closest_pair()` to compare two collections and find the pair with the smallest distance.

```python
sources = Part.get_edges("SOURCE_EDGE*")
candidates = Part.get_bodies("TARGET_BODY*")

result = Measurement.get_closest_pair(sources, candidates)

print(result.distance)
print(result.source_object)
print(result.destination_object)
```

The method checks every source-candidate combination and skips combinations containing the same NX tagged object. For NX objects, `source_object` and `destination_object` are NXOpenKit wrappers for the objects in the closest pair.

## Working with Point3d Values

`Point3d` is useful when one side of a measurement is not represented by a modeled NX object:

```python
from nxopenkit import Measurement, Point3d

origin = Point3d(0, 0, 0)
point = Point3d(10, 20, 30)

result = Measurement.get_minimum_dist(origin, point)
print(result.distance)
```

You can convert a measured point to another representation:

```python
coordinates = result.point_on_destination.to_tuple()
x, y, z = result.point_on_destination.to_list()

nx_point = result.point_on_destination.to_nx
```

Use `to_tuple()` or `to_list()` for plain Python coordinate values and `to_nx` for an NX Open `Point3d` value.

## Practical Example

The following example finds the body closest to a named NX point and prints the closest locations on both objects:

```python
from nxopenkit import Measurement, Part

source = Part.get_points("SOURCE_POINT")[0]
bodies = Part.get_bodies("BODY_*")

result = Measurement.get_closest_object(source, bodies)

if result.destination_object is None:
    print("No valid destination object was found.")
else:
    print("Distance:", result.distance)
    print("Closest body:", result.destination_object.name)
    print("Point on source:", result.point_on_source)
    print("Point on destination:", result.point_on_destination)
```
