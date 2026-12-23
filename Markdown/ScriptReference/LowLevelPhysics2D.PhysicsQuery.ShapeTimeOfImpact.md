---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsQuery.ShapeTimeOfImpact.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsQuery.ShapeTimeOfImpact.html"
source_sha256: 4e78eeb2eadfeed473b1187e45d6ad8c6fbd3cd025601776dd5c42f2c6316307
---

# [PhysicsQuery](LowLevelPhysics2D.PhysicsQuery.md).ShapeTimeOfImpact

## Declaration

```csharp
public static LowLevelPhysics2D.PhysicsQuery.TimeOfImpactResult ShapeTimeOfImpact(LowLevelPhysics2D.PhysicsQuery.TimeOfImpactInput toiInput);
```

### Parameters

| Parameter | Description |
| --- | --- |
| toiInput | The input describing the shapes and how they should move. |

### Returns

**TimeOfImpactResult**
The time of impact result.

### Description

Calculate the upper bound on time before two shape proxies penetrate i.e. the time-of-impact.
Time is represented as a fraction in the range [0, maxInterval].
This uses a swept separating axis and may miss some intermediate, non-tunneling collisions.
