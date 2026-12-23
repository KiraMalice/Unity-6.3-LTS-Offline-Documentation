---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsAABB.CastRay.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsAABB.CastRay.html"
source_sha256: 371a6cb10d33141c2b8d952fdec75f19a831e83dac07aac45e5d78ec20834262
---

# [PhysicsAABB](LowLevelPhysics2D.PhysicsAABB.md).CastRay

## Declaration

```csharp
public LowLevelPhysics2D.PhysicsQuery.CastResult CastRay(LowLevelPhysics2D.PhysicsQuery.CastRayInput castRayInput);
```

### Parameters

| Parameter | Description |
| --- | --- |
| castRayInput | The configuration of the ray to cast. |

### Returns

**CastResult**
The results of the intersection test.

### Description

Perform a raycast against this AABB.
Nothing will be detected if the ray starts inside the AABB.
To check if the ray starts inside the AABB use [PhysicsAABB.OverlapPoint](LowLevelPhysics2D.PhysicsAABB.OverlapPoint.md).
