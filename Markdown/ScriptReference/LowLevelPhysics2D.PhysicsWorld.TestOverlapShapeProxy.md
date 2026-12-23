---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld.TestOverlapShapeProxy.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld.TestOverlapShapeProxy.html"
source_sha256: 9defcf57626dc6223ddaf3d3a66a8f46550a687e764d4854f3c2d61c82b6830d
---

# [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).TestOverlapShapeProxy

## Declaration

```csharp
public bool TestOverlapShapeProxy(LowLevelPhysics2D.PhysicsShape.ShapeProxy shapeProxy,
LowLevelPhysics2D.PhysicsQuery.QueryFilter filter);
```

### Parameters

| Parameter | Description |
| --- | --- |
| shapeProxy | The shape proxy to use. This must be in world-space. |
| filter | The filter to control the result returned. |

### Returns

**bool**
If the query overlaps anything.

### Description

Test if the provided shape proxy overlaps any shapes.
