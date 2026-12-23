---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld.CastGeometry.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld.CastGeometry.html"
source_sha256: 0dd4cfe4740cdd697f63141e7a2d8bf72e32b7eb2e483d9b3df85b996e1bc7b2
---

# [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).CastGeometry

## Declaration

```csharp
public NativeArray<WorldCastResult> CastGeometry(LowLevelPhysics2D.CircleGeometry geometry,
Vector2 translation,
LowLevelPhysics2D.PhysicsQuery.QueryFilter filter,
LowLevelPhysics2D.PhysicsQuery.WorldCastMode castMode,
Unity.Collections.Allocator allocator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| geometry | The Circle geometry used to cast through the world. This must be in world-space. |
| translation | The translation relative to the geometry defining the direction the geometry will move through the world. |
| filter | The filter to control what results are returned. |
| castMode | Controls how many and in what order the results are returned. |
| allocator | The memory allocator to use for the results. This can only be [Allocator.Temp](Unity.Collections.Allocator.Temp.md), [Allocator.TempJob](Unity.Collections.Allocator.TempJob.md) or [Allocator.Persistent](Unity.Collections.Allocator.Persistent.md). |

### Returns

**NativeArray<WorldCastResult>**
The query cast results. This NativeArray must be disposed of after use otherwise leaks will occur. The exception to this is if the array is empty.

### Description

Returns the shape(s) that intersect the specified Circle geometry as it is cast through the world.
See [QueryFilter](LowLevelPhysics2D.PhysicsQuery.QueryFilter.md), [WorldCastMode](LowLevelPhysics2D.PhysicsQuery.WorldCastMode.md), [WorldCastResult](LowLevelPhysics2D.PhysicsQuery.WorldCastResult.md) and [Allocator](Unity.Collections.Allocator.md)

---

## Declaration

```csharp
public NativeArray<WorldCastResult> CastGeometry(LowLevelPhysics2D.CapsuleGeometry geometry,
Vector2 translation,
LowLevelPhysics2D.PhysicsQuery.QueryFilter filter,
LowLevelPhysics2D.PhysicsQuery.WorldCastMode castMode,
Unity.Collections.Allocator allocator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| geometry | The Capsule geometry used to cast through the world. This must be in world-space. |
| translation | The translation relative to the geometry defining the direction the geometry will move through the world. |
| filter | The filter to control what results are returned. |
| castMode | Controls how many and in what order the results are returned. |
| allocator | The memory allocator to use for the results. This can only be [Allocator.Temp](Unity.Collections.Allocator.Temp.md), [Allocator.TempJob](Unity.Collections.Allocator.TempJob.md) or [Allocator.Persistent](Unity.Collections.Allocator.Persistent.md). |

### Returns

**NativeArray<WorldCastResult>**
The query cast results. This NativeArray must be disposed of after use otherwise leaks will occur. The exception to this is if the array is empty.

### Description

Returns the shape(s) that intersect the specified Capsule geometry as it is cast through the world.
See [QueryFilter](LowLevelPhysics2D.PhysicsQuery.QueryFilter.md), [WorldCastMode](LowLevelPhysics2D.PhysicsQuery.WorldCastMode.md), [WorldCastResult](LowLevelPhysics2D.PhysicsQuery.WorldCastResult.md) and [Allocator](Unity.Collections.Allocator.md).

---

## Declaration

```csharp
public NativeArray<WorldCastResult> CastGeometry(LowLevelPhysics2D.PolygonGeometry geometry,
Vector2 translation,
LowLevelPhysics2D.PhysicsQuery.QueryFilter filter,
LowLevelPhysics2D.PhysicsQuery.WorldCastMode castMode,
Unity.Collections.Allocator allocator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| geometry | The Polygon geometry used to cast through the world. This must be in world-space. |
| translation | The translation relative to the geometry defining the direction the geometry will move through the world. |
| filter | The filter to control what results are returned. |
| castMode | Controls how many and in what order the results are returned. |
| allocator | The memory allocator to use for the results. This can only be [Allocator.Temp](Unity.Collections.Allocator.Temp.md), [Allocator.TempJob](Unity.Collections.Allocator.TempJob.md) or [Allocator.Persistent](Unity.Collections.Allocator.Persistent.md). |

### Returns

**NativeArray<WorldCastResult>**
The query cast results. This NativeArray must be disposed of after use otherwise leaks will occur. The exception to this is if the array is empty.

### Description

Returns the shape(s) that intersect the specified Polygon geometry as it is cast through the world.
See [QueryFilter](LowLevelPhysics2D.PhysicsQuery.QueryFilter.md), [WorldCastMode](LowLevelPhysics2D.PhysicsQuery.WorldCastMode.md), [WorldCastResult](LowLevelPhysics2D.PhysicsQuery.WorldCastResult.md) and [Allocator](Unity.Collections.Allocator.md).
