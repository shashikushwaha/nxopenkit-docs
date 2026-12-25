# Assembly components

`Component` wraps an NX assembly occurrence and inherits `DisplayableObject`.
Its name and tag identify the occurrence in the current NX session. A prototype
part may be shared by several occurrences.

```python
from nxopenkit import Component, Part, Point3d

part = Part.work_part()
root = Component.root(part)
for component in part.components(recursive=True):
    print(component.name, component.display_name, component.reference_set)
    placement = component.get_position()
    assembly_point = placement.to_world(Point3d(1, 2, 3))
    local_point = placement.to_local(assembly_point)
```

## Hierarchy and placement

- `Component.root(part)` returns the assembly root or None for a piece part.
  With no argument it uses the work part.
- `part.components()` returns direct children. Use `recursive=True` for all descendants.
- `get_children()`, `get_parent()` and `get_descendants()` traverse the tree.
- `get_position()` returns a `ComponentPosition` with origin and three axes.
  Coordinates use the frame returned by NX GetPosition and work-part length units.
  For nested assemblies, verify the relevant assembly frame before combining transforms.
- `get_prototype_part()` returns a Part when available without explicitly loading
  it. `find_occurrence(prototype)` resolves a wrapped prototype object in this
  occurrence, or returns None when NX cannot resolve it.
- `get_constraints()` returns directly connected constraints as TaggedObject
  wrappers. Unloaded owning parts may have no available constraints.

## Display and state

All displayable wrappers support `show()`, `hide()`, `is_blanked()`,
`highlight()`, `unhighlight()`, and the `color` and `layer` properties.
Unblanking does not override layer or arrangement visibility. Component display
changes can depend on the assembly's layer settings.

`is_suppressed` reports explicit suppression in the controlling arrangement;
ancestor suppression is separate. `is_fixed` and `is_non_geometric()` report
the corresponding NX states. `suppress()`, `unsuppress()` and
`set_reference_set(name)` modify the assembly. NX may require an assembly
license and loaded owner parts. These changes are not saved automatically.
`translate(Vector3d(...))` requests a translation in the directly owning
assembly's frame. Positioning constraints may restrict the result.

Use `Selection.get_selected(Component)` to inspect components selected in the
NX window. The `to_nx` property provides access to the native occurrence.
