---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld.OverlapPoint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld.OverlapPoint.html"
source_sha256: 760d38d748f6aa6c61c5131d4eb12c814822b9bef2c472a89d18331b6a39d460
---

# [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).OverlapPoint

## Declaration

```csharp
public NativeArray<WorldOverlapResult> OverlapPoint(Vector2 point,
LowLevelPhysics2D.PhysicsQuery.QueryFilter filter,
Unity.Collections.Allocator allocator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| point | The point used to check overlap. This must be in world-space. |
| filter | The filter to control what results are returned. |
| allocator | The memory allocator to use for the results. This can only be [Allocator.Temp](Unity.Collections.Allocator.Temp.md), [Allocator.TempJob](Unity.Collections.Allocator.TempJob.md) or [Allocator.Persistent](Unity.Collections.Allocator.Persistent.md). |

### Returns

**NativeArray<WorldOverlapResult>**
The query overlap results. This NativeArray must be disposed of after use otherwise leaks will occur. The exception to this is if the array is empty.

### Description

Returns all shapes that overlap the provided point.
See [QueryFilter](LowLevelPhysics2D.PhysicsQuery.QueryFilter.md), [WorldOverlapResult](LowLevelPhysics2D.PhysicsQuery.WorldOverlapResult.md) and [Allocator](Unity.Collections.Allocator.md).
