---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsChain.CastRay.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsChain.CastRay.html"
source_sha256: 72d07fbd6d3ec7cc8658cf91d47c052ca76b3b76c8f137d8e1dab09fdad9f313
---

# [PhysicsChain](LowLevelPhysics2D.PhysicsChain.md).CastRay

## Declaration

```csharp
public LowLevelPhysics2D.PhysicsQuery.CastResult CastRay(LowLevelPhysics2D.PhysicsQuery.CastRayInput castRayInput,
out LowLevelPhysics2D.PhysicsShape chainSegmentShape);
```

### Parameters

| Parameter | Description |
| --- | --- |
| castRayInput | The configuration of the ray to cast. |
| chainSegmentShape | A reference to the chain segment shape that the query found. |

### Returns

**CastResult**
The intersection details, if any, that were found.

### Description

Check if a ray intersects the chain.
See [CastResult](LowLevelPhysics2D.PhysicsQuery.CastResult.md).
