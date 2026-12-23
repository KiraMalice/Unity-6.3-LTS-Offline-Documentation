---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld.OverlapShape.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld.OverlapShape.html"
source_sha256: ec596b93f8176cacf4cbe4459f74a1a7eabb07b05f65314863d41f7f01b94c7d
---

# [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).OverlapShape

## Declaration

```csharp
public NativeArray<WorldOverlapResult> OverlapShape(LowLevelPhysics2D.PhysicsShape shape,
LowLevelPhysics2D.PhysicsQuery.QueryFilter filter,
Unity.Collections.Allocator allocator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| shape | The shape used to check overlap. |
| filter | The filter to control what results are returned. |
| allocator | The memory allocator to use for the results. This can only be [Allocator.Temp](Unity.Collections.Allocator.Temp.md), [Allocator.TempJob](Unity.Collections.Allocator.TempJob.md) or [Allocator.Persistent](Unity.Collections.Allocator.Persistent.md). |

### Returns

**NativeArray<WorldOverlapResult>**
The query overlap results. This NativeArray must be disposed of after use otherwise leaks will occur. The exception to this is if the array is empty.

### Description

Returns all shapes that overlap the provided shape.
The selected shape is excluded from any results and must be in this world otherwise a warning will be produced.
