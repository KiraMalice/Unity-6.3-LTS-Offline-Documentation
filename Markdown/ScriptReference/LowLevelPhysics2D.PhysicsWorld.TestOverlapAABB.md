---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld.TestOverlapAABB.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld.TestOverlapAABB.html"
source_sha256: b897545b4d651a04005a0c8e5ba95f90afcbeb9cf5d0788b847c4e6870530cac
---

# [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).TestOverlapAABB

## Declaration

```csharp
public bool TestOverlapAABB(LowLevelPhysics2D.PhysicsAABB aabb,
LowLevelPhysics2D.PhysicsQuery.QueryFilter filter);
```

### Parameters

| Parameter | Description |
| --- | --- |
| aabb | The AABB used to check overlap. This must be in world-space. |
| filter | The filter to control the result returned. |

### Returns

**bool**
If the query overlaps anything.

### Description

Tests if the provided AABB potentially overlaps any shapes.
The overlap is between AABB of shapes in the world therefore it may not result in an exact overlap of any shape itself.
See [PhysicsAABB](LowLevelPhysics2D.PhysicsAABB.md) and [QueryFilter](LowLevelPhysics2D.PhysicsQuery.QueryFilter.md).
