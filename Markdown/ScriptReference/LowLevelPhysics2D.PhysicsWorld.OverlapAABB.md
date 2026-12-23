---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld.OverlapAABB.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld.OverlapAABB.html"
source_sha256: e1fd4097e367a3ee7c877a806b71ab06b3377eaee2bb818f48dc387731fec742
---

# [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).OverlapAABB

## Declaration

```csharp
public NativeArray<WorldOverlapResult> OverlapAABB(LowLevelPhysics2D.PhysicsAABB aabb,
LowLevelPhysics2D.PhysicsQuery.QueryFilter filter,
Unity.Collections.Allocator allocator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| aabb | The AABB used to check overlap. This must be in world-space. |
| filter | The filter to control what results are returned. |
| allocator | The memory allocator to use for the results. This can only be [Allocator.Temp](Unity.Collections.Allocator.Temp.md), [Allocator.TempJob](Unity.Collections.Allocator.TempJob.md) or [Allocator.Persistent](Unity.Collections.Allocator.Persistent.md). |

### Returns

**NativeArray<WorldOverlapResult>**
The query overlap results. This NativeArray must be disposed of after use otherwise leaks will occur. The exception to this is if the array is empty.

### Description

Returns all shapes that potentially overlap the provided AABB.
The overlap is between AABB of shapes in the world therefore it may not result in an exact overlap of the shape itself.
See [PhysicsAABB](LowLevelPhysics2D.PhysicsAABB.md), [QueryFilter](LowLevelPhysics2D.PhysicsQuery.QueryFilter.md), [WorldOverlapResult](LowLevelPhysics2D.PhysicsQuery.WorldOverlapResult.md) and [Allocator](Unity.Collections.Allocator.md).
