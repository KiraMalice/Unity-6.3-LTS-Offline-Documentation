---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsChain.CastShape.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsChain.CastShape.html"
source_sha256: 223f2245069157859997971365480b41952dd801ddb0f7ac016c29532280015c
---

# [PhysicsChain](LowLevelPhysics2D.PhysicsChain.md).CastShape

## Declaration

```csharp
public LowLevelPhysics2D.PhysicsQuery.CastResult CastShape(LowLevelPhysics2D.PhysicsQuery.CastShapeInput input,
out LowLevelPhysics2D.PhysicsShape chainSegmentShape);
```

### Parameters

| Parameter | Description |
| --- | --- |
| input | The cast shape input used to check for intersection. |
| chainSegmentShape | A reference to the chain segment shape that the query found. |

### Returns

**CastResult**
The results of the intersection test.

### Description

Calculate if a cast shape intersects the chain.
See [CastShapeInput](LowLevelPhysics2D.PhysicsQuery.CastShapeInput.md) and [CastResult](LowLevelPhysics2D.PhysicsQuery.CastResult.md).
