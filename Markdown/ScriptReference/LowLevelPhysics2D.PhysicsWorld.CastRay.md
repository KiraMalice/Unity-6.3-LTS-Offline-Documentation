---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld.CastRay.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld.CastRay.html"
source_sha256: b73b0652337ff336a742666170381a1e176df741832ce6eae84498e859f8ae59
---

# [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).CastRay

## Declaration

```csharp
public NativeArray<WorldCastResult> CastRay(LowLevelPhysics2D.PhysicsQuery.CastRayInput input,
LowLevelPhysics2D.PhysicsQuery.QueryFilter filter,
LowLevelPhysics2D.PhysicsQuery.WorldCastMode castMode,
Unity.Collections.Allocator allocator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| input | The configuration of the ray to cast. |
| filter | The filter to control what results are returned. |
| castMode | Controls how many and in what order the results are returned. |
| allocator | The memory allocator to use for the results. This can only be [Allocator.Temp](Unity.Collections.Allocator.Temp.md), [Allocator.TempJob](Unity.Collections.Allocator.TempJob.md) or [Allocator.Persistent](Unity.Collections.Allocator.Persistent.md). |

### Returns

**NativeArray<WorldCastResult>**
The query cast results. This NativeArray must be disposed of after use otherwise leaks will occur. The exception to this is if the array is empty.

### Description

Returns the shape(s) that intersect the specified Ray.
Technically this is a line-segment and not an infinite ray.
See [QueryFilter](LowLevelPhysics2D.PhysicsQuery.QueryFilter.md), [WorldCastMode](LowLevelPhysics2D.PhysicsQuery.WorldCastMode.md), [WorldCastResult](LowLevelPhysics2D.PhysicsQuery.WorldCastResult.md) and [Allocator](Unity.Collections.Allocator.md).
