---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.SegmentGeometry.ClosestPoint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.SegmentGeometry.ClosestPoint.html"
source_sha256: de72fe8274ae288b6a491267cb68f419ec3eb9d1929888660acc44fd6b06432b
---

# [SegmentGeometry](LowLevelPhysics2D.SegmentGeometry.md).ClosestPoint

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
