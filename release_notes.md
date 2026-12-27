# Release notes

## 1.3.0

- Add JSON model creation, validation, replay and parameter updates.
- Add part-wide naming, persistent entity lookup and feature history inspection.
- Add semantic topology selection, curved profile validation and geometry verification.
- Add assembly constraints, view fitting and PNG capture.
- Add MCP tools for model operations, bulk naming, structured creation responses,
  transaction references and bridge restart.

Native NX integration requires verification in a licensed NX session. JSON replay
supports the feature types documented in the model definition guide.

## 1.2.0

### Features

- Create sketches on coordinate systems, faces, datum planes and geometric planes, with origin and reverse-direction options.
- Create and edit sketch geometry, apply geometric constraints and dimensions, and inspect constraint status.
- Create holes, trim bodies, edge and face blends, chamfers and feature patterns, including along-path patterns.
- Export STEP files using AP203, AP214 and AP242 with grouped export options.
- Inspect body mass properties, faces, curves, edges, points and datum geometry through Python wrappers.
- Read the NX UI selection and use agent tool functions to preview, apply and undo selected-edge blends.
- Create assembly occurrences with `AssembleFeature`, inspect component hierarchies
  with `Component`, and create assembly cuts.
- Create WAVE links and studio splines from control poles or through points.
- Add modeling builders for additional curve, surface, body and face operations,
  including bridge curves, draft, rib, shell, sew, swept, thicken, thread and tube.
- Inspect and edit supported existing features through shared property and
  expression APIs. Feature naming also covers output entities.

### Improvements and fixes

- Improve builder cleanup and undo handling after failed operations.
- Correct connected-curve seed handling and zero-vector angle errors.
- Roll back uncommitted builder configuration on cancellation or failure.
- Preserve existing destination files when Save As fails. Add `Part.save()`
  and `Part.save_and_close()` while retaining historical `Part.save_close()` behavior.
- Preserve the loft output type when `settings()` omits `solid`. Support
  alignment, patch, construction, flow and shape controls.
- Validate spline parameter counts and nonperiodic knot counts, and reject
  boolean coordinates in `Point3d` and `Vector3d`.
- Add standalone regression tests and NX integration tests for assembly,
  WAVE, splines and lofts.
- Build platform-specific wheels in an isolated staging directory.

### Compatibility

The package targets Python 3.8 and later. Native wheels must match the
Python ABI and operating system used by NX. NX integration and native
wheel builds require a matching environment. A Windows CPython 3.8 wheel
was built successfully during verification. NX integration tests require a
licensed NX session and remain to be verified in that environment. NXOpenKit
does not supply or bypass Siemens licenses. Use requires valid Siemens
entitlements and compliance with Siemens terms.

For MCP use, ensure the NX journal loads the intended NXOpenKit build and
restart the journal and MCP server after upgrading. A matching version number
alone does not establish that the running session has the latest exports.

The agent functions require an NX UI host and an adapter for the agent
transport. Preview results are temporary.

## Earlier releases

Refer to the project repository for earlier release history.
