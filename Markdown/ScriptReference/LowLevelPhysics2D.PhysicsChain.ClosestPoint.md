---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsChain.ClosestPoint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsChain.ClosestPoint.html"
source_sha256: 35ea294d5304a738fd73e9c0bb550ad613cbdbd5725092cc5aa83a1c503640cb
---

# [PhysicsChain](LowLevelPhysics2D.PhysicsChain.md).ClosestPoint

## Declaration

```csharp
public Vector2 ClosestPoint(Vector2 point,
out LowLevelPhysics2D.PhysicsShape chainSegmentShape);
```

### Parameters

| Parameter | Description |
| --- | --- |
| target | The point to check. |
| chainSegmentShape | A reference to the chain segment shape that the query found. |

### Returns

**Vector2**
The closest point on the shape to the specified point.

### Description

Calculate the closest point on this chain to the specified point.
