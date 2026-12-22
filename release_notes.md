# Release notes

## 1.2.0

### Features

- Create sketches on coordinate systems, faces, datum planes and geometric planes, with origin and reverse-direction options.
- Create and edit sketch geometry, apply geometric constraints and dimensions, and inspect constraint status.
- Create holes, trim bodies, edge and face blends, chamfers and feature patterns, including along-path patterns.
- Export STEP files using AP203, AP214 and AP242 with grouped export options.
- Inspect body mass properties, faces, curves, edges, points and datum geometry through Python wrappers.
- Read the NX UI selection and use agent tool functions to preview, apply and undo selected-edge blends.

### Improvements and fixes

- Improve builder cleanup and undo handling after failed operations.
- Correct connected-curve seed handling and zero-vector angle errors.
- Add standalone regression tests and a manually triggered NX integration workflow.
- Build platform-specific wheels in an isolated staging directory.

### Compatibility

The package targets Python 3.8 and later. Native wheels must match the
Python ABI and operating system used by NX. NX integration and native
wheel builds require verification in a configured NX environment. Any NX
version using Python 3.6 or later can be considered, subject to the package's
Python 3.8 minimum and availability of a matching wheel.

The agent functions require an NX UI host and an adapter for the agent
transport. Preview results are temporary.

## Earlier releases

Refer to the project repository for earlier release history.
