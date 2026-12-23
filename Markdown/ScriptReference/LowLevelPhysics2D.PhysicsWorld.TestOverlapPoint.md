---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld.TestOverlapPoint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld.TestOverlapPoint.html"
source_sha256: 61e7989ab6b2caf5d7716afddd9c1cf03a974d7c5d6c9b6fbe408c896d33ef88
---

# [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).TestOverlapPoint

## Declaration

```csharp
public bool TestOverlapPoint(Vector2 point,
LowLevelPhysics2D.PhysicsQuery.QueryFilter filter);
```

### Parameters

| Parameter | Description |
| --- | --- |
| point | The point used to check overlap. This must be in world-space. |
| filter | The filter to control the result returned. |

### Returns

**bool**
If the query overlaps anything.

### Description

Tests if the provided point overlaps any shapes.
See [QueryFilter](LowLevelPhysics2D.PhysicsQuery.QueryFilter.md).
