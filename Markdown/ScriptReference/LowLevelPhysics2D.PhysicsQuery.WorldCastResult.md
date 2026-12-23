---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsQuery.WorldCastResult.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsQuery.WorldCastResult.html"
source_sha256: 348e36e39490d742b483ed536b76729a2ef18d7dcd6f2739d9960a33fc065b8b
---

# WorldCastResult

struct in
UnityEngine.LowLevelPhysics2D

/

Implemented in:[UnityEngine.Physics2DModule](UnityEngine.Physics2DModule.md)

## Declaration

```csharp

```

### Description

The results from performing any Cast query against the [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).

### Properties

| Property | Description |
| --- | --- |
| [fraction](LowLevelPhysics2D.PhysicsQuery.WorldCastResult-fraction.md) | The fraction of the query cast distance the shape would move to the point of detection, in the range [0, 1]. |
| [isValid](LowLevelPhysics2D.PhysicsQuery.WorldCastResult-isValid.md) | Check if the result is valid. |
| [normal](LowLevelPhysics2D.PhysicsQuery.WorldCastResult-normal.md) | The surface normal at the point of contact. In all non-overlapped cases, this will be a unit-normal. If there was an initial overlap, the normal will be zero (degenerate) along with the WorldCastResult.fraction being zero and WorldCastResult.point being an arbitrary point in the overlapped region. See WorldCastResult.point. |
| [point](LowLevelPhysics2D.PhysicsQuery.WorldCastResult-point.md) | The point of contact. |
| [shape](LowLevelPhysics2D.PhysicsQuery.WorldCastResult-shape.md) | The shape that was detected by the cast. |
