---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.ChainSegmentGeometry.ClosestPoint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.ChainSegmentGeometry.ClosestPoint.html"
source_sha256: 3fbf09aa655f6a4acc040c9ca12bd86dff4d770ab51cb9cc04bce81ee3cacff3
---

# [ChainSegmentGeometry](LowLevelPhysics2D.ChainSegmentGeometry.md).ClosestPoint

## Declaration

```csharp
public Vector2 ClosestPoint(LowLevelPhysics2D.PhysicsTransform transform,
Vector2 point);
```

### Parameters

| Parameter | Description |
| --- | --- |
| transform | The Transform to use on this geometry. |
| point | The point to check. |

### Returns

**Vector2**
The closest point on the geometry to the specified point.

### Description

Calculate the closest point on this geometry to the specified point.
