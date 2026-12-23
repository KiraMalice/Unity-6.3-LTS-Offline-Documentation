---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsShape.CastShape.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsShape.CastShape.html"
source_sha256: 86f7f1c3ba1851991fade85eb1359758f232ed855772eec5b9f9068e40dbf274
---

# [PhysicsShape](LowLevelPhysics2D.PhysicsShape.md).CastShape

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

Calculate if a cast shape intersects the shape.
Initially touching shapes are treated as a miss. You should check for overlap first if initial overlap is required.
See [CastShapeInput](LowLevelPhysics2D.PhysicsQuery.CastShapeInput.md) and [CastResult](LowLevelPhysics2D.PhysicsQuery.CastResult.md).
