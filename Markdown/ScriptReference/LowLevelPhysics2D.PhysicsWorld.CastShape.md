---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld.CastShape.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld.CastShape.html"
source_sha256: df03b31ab1c2dd629437182fa24a85229a62c207720a9654408dda39e20f37d5
---

# [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).CastShape

## Declaration

```csharp
public NativeArray<WorldCastResult> CastShape(LowLevelPhysics2D.PhysicsShape shape,
Vector2 translation,
LowLevelPhysics2D.PhysicsQuery.QueryFilter filter,
LowLevelPhysics2D.PhysicsQuery.WorldCastMode castMode,
Unity.Collections.Allocator allocator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| shape | The shape used to cast through the world. |
| translation | The translation relative to the shape pose defining the direction the shape geometry will move through the world. |
| filter | The filter to control what results are returned. |
| castMode | Controls how many and in what order the results are returned. |
| allocator | The memory allocator to use for the results. This can only be [Allocator.Temp](Unity.Collections.Allocator.Temp.md), [Allocator.TempJob](Unity.Collections.Allocator.TempJob.md) or [Allocator.Persistent](Unity.Collections.Allocator.Persistent.md). |

### Returns

**NativeArray<WorldCastResult>**
The query cast results. This NativeArray must be disposed of after use otherwise leaks will occur. The exception to this is if the array is empty.

### Description

Returns the shape(s) that intersect the specified shape as it is cast through the world.
The selected shape is excluded from any results and must be in this world otherwise a warning will be produced.
Neither [PhysicsShape.ShapeType.Segment](LowLevelPhysics2D.PhysicsShape.ShapeType.Segment.md) or [PhysicsShape.ShapeType.ChainSegment](LowLevelPhysics2D.PhysicsShape.ShapeType.ChainSegment.md) shape types are supported.
See [QueryFilter](LowLevelPhysics2D.PhysicsQuery.QueryFilter.md), [WorldCastMode](LowLevelPhysics2D.PhysicsQuery.WorldCastMode.md), [WorldCastResult](LowLevelPhysics2D.PhysicsQuery.WorldCastResult.md) and [Allocator](Unity.Collections.Allocator.md).
