---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld.CastShapeProxy.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld.CastShapeProxy.html"
source_sha256: e370106cdaa0131a54dae79dfbfa299fd9eba8f34b3e427a752cc5b702094028
---

# [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).CastShapeProxy

## Declaration

```csharp
public NativeArray<WorldCastResult> CastShapeProxy(LowLevelPhysics2D.PhysicsShape.ShapeProxy shapeProxy,
Vector2 translation,
LowLevelPhysics2D.PhysicsQuery.QueryFilter filter,
LowLevelPhysics2D.PhysicsQuery.WorldCastMode castMode,
Unity.Collections.Allocator allocator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| shapeProxy | The shape proxy to use. This must be in world-space. |
| translation | The translation relative to the shape proxy defining the direction the shape proxy will move through the world. |
| filter | The filter to control what results are returned. |
| castMode | Controls how many and in what order the results are returned. |
| allocator | The memory allocator to use for the results. This can only be [Allocator.Temp](Unity.Collections.Allocator.Temp.md), [Allocator.TempJob](Unity.Collections.Allocator.TempJob.md) or [Allocator.Persistent](Unity.Collections.Allocator.Persistent.md). |

### Returns

**NativeArray<WorldCastResult>**
The query cast results. This NativeArray must be disposed of after use otherwise leaks will occur. The exception to this is if the array is empty.

### Description

Returns the shape(s) that intersect the specified Circle geometry as it is cast through the world.
See [QueryFilter](LowLevelPhysics2D.PhysicsQuery.QueryFilter.md), [WorldCastMode](LowLevelPhysics2D.PhysicsQuery.WorldCastMode.md), [WorldCastResult](LowLevelPhysics2D.PhysicsQuery.WorldCastResult.md) and [Allocator](Unity.Collections.Allocator.md).
