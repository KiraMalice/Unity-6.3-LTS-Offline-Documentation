---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsQuery.CastShapeInput.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsQuery.CastShapeInput.html"
source_sha256: 90da31a3c7bd0c4c46893d0bfa0309417051e6c09d0744dedf71c069d78c8522
---

# CastShapeInput

struct in
UnityEngine.LowLevelPhysics2D

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

Cast shape arguments used by CastShape queries.
To use existing shape geometries, use the helper constructors that allow creation via a specific shape geometry type.

### Properties

| Property | Description |
| --- | --- |
| [canEncroach](LowLevelPhysics2D.PhysicsQuery.CastShapeInput-canEncroach.md) | Allow cast shape to encroach when initially touching. This only works if the radius is greater than zero. |
| [maxFraction](LowLevelPhysics2D.PhysicsQuery.CastShapeInput-maxFraction.md) | The maximum fraction of the translation to consider in the range (0 to 1), typically 1. |
| [shapeProxy](LowLevelPhysics2D.PhysicsQuery.CastShapeInput-shapeProxy.md) | A proxy to the shape. |
| [translation](LowLevelPhysics2D.PhysicsQuery.CastShapeInput-translation.md) | Translation of the cast shape. |

### Constructors

| Constructor | Description |
| --- | --- |
| [PhysicsQuery.CastShapeInput](LowLevelPhysics2D.PhysicsQuery.CastShapeInput-ctor.md) | Create a default cast shape input. |

### Static Methods

| Method | Description |
| --- | --- |
| [FromShape](LowLevelPhysics2D.PhysicsQuery.CastShapeInput.FromShape.md) | Create a CastShapeInput the specified world shape. The geometry will automatically be translated into world-space. |
