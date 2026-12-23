---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.ChainGeometry.CastShape.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.ChainGeometry.CastShape.html"
source_sha256: 478f64b31b4a638406403f4a0c068069096cbefb9b4d5c3e19a5af5f6e047b2f
---

# [ChainGeometry](LowLevelPhysics2D.ChainGeometry.md).CastShape

## Declaration

```csharp
public LowLevelPhysics2D.PhysicsQuery.CastResult CastShape(LowLevelPhysics2D.PhysicsQuery.CastShapeInput input);
```

### Parameters

| Parameter | Description |
| --- | --- |
| input | The cast shape input used to check for intersection. |

### Returns

**CastResult**
The results of the intersection test.

### Description

Calculate if a cast shape intersects the geometry.
Initially touching shapes are treated as a miss. You should check for overlap first if initial overlap is required.
See [CastShapeInput](LowLevelPhysics2D.PhysicsQuery.CastShapeInput.md) and [CastResult](LowLevelPhysics2D.PhysicsQuery.CastResult.md).
