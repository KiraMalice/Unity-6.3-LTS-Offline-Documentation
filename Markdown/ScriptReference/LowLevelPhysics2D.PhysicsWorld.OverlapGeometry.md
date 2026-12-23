---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld.OverlapGeometry.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld.OverlapGeometry.html"
source_sha256: 2f54dd13986bc9a011608cd35aa4368934e0472fc18f72d9a12df29b61d80d7f
---

# [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).OverlapGeometry

## Declaration

```csharp
public NativeArray<WorldOverlapResult> OverlapGeometry(LowLevelPhysics2D.CircleGeometry geometry,
LowLevelPhysics2D.PhysicsQuery.QueryFilter filter,
Unity.Collections.Allocator allocator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| geometry | The Circle geometry used to check overlap. This must be in world-space. |
| filter | The filter to control what results are returned. |
| allocator | The memory allocator to use for the results. This can only be [Allocator.Temp](Unity.Collections.Allocator.Temp.md), [Allocator.TempJob](Unity.Collections.Allocator.TempJob.md) or [Allocator.Persistent](Unity.Collections.Allocator.Persistent.md). |

### Returns

**NativeArray<WorldOverlapResult>**
The query overlap results. This NativeArray must be disposed of after use otherwise leaks will occur. The exception to this is if the array is empty.

### Description

Returns all shapes that overlap the provided Circle geometry.
A circle with a radius of zero is equivalent to [PhysicsWorld.OverlapPoint](LowLevelPhysics2D.PhysicsWorld.OverlapPoint.md).
See [CircleGeometry](LowLevelPhysics2D.CircleGeometry.md), [QueryFilter](LowLevelPhysics2D.PhysicsQuery.QueryFilter.md), [WorldOverlapResult](LowLevelPhysics2D.PhysicsQuery.WorldOverlapResult.md) and [Allocator](Unity.Collections.Allocator.md)

---

## Declaration

```csharp
public NativeArray<WorldOverlapResult> OverlapGeometry(LowLevelPhysics2D.CapsuleGeometry geometry,
LowLevelPhysics2D.PhysicsQuery.QueryFilter filter,
Unity.Collections.Allocator allocator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| geometry | The Capsule geometry used to check overlap. This must be in world-space. |
| filter | The filter to control what results are returned. |
| allocator | The memory allocator to use for the results. This can only be [Allocator.Temp](Unity.Collections.Allocator.Temp.md), [Allocator.TempJob](Unity.Collections.Allocator.TempJob.md) or [Allocator.Persistent](Unity.Collections.Allocator.Persistent.md). |

### Returns

**NativeArray<WorldOverlapResult>**
The query overlap results. This NativeArray must be disposed of after use otherwise leaks will occur. The exception to this is if the array is empty.

### Description

Returns all shapes that overlap the provided Capsule geometry.
See [CapsuleGeometry](LowLevelPhysics2D.CapsuleGeometry.md), [QueryFilter](LowLevelPhysics2D.PhysicsQuery.QueryFilter.md), [WorldOverlapResult](LowLevelPhysics2D.PhysicsQuery.WorldOverlapResult.md) and [Allocator](Unity.Collections.Allocator.md).

---

## Declaration

```csharp
public NativeArray<WorldOverlapResult> OverlapGeometry(LowLevelPhysics2D.PolygonGeometry geometry,
LowLevelPhysics2D.PhysicsQuery.QueryFilter filter,
Unity.Collections.Allocator allocator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| geometry | The Polygon geometry used to check overlap. This must be in world-space. |
| filter | The filter to control what results are returned. |
| allocator | The memory allocator to use for the results. This can only be [Allocator.Temp](Unity.Collections.Allocator.Temp.md), [Allocator.TempJob](Unity.Collections.Allocator.TempJob.md) or [Allocator.Persistent](Unity.Collections.Allocator.Persistent.md). |

### Returns

**NativeArray<WorldOverlapResult>**
The query overlap results. This NativeArray must be disposed of after use otherwise leaks will occur. The exception to this is if the array is empty.

### Description

Returns all shapes that overlap the provided Polygon geometry.
See [PolygonGeometry](LowLevelPhysics2D.PolygonGeometry.md), [QueryFilter](LowLevelPhysics2D.PhysicsQuery.QueryFilter.md), [WorldOverlapResult](LowLevelPhysics2D.PhysicsQuery.WorldOverlapResult.md) and [Allocator](Unity.Collections.Allocator.md).

---

## Declaration

```csharp
public NativeArray<WorldOverlapResult> OverlapGeometry(LowLevelPhysics2D.SegmentGeometry geometry,
LowLevelPhysics2D.PhysicsQuery.QueryFilter filter,
Unity.Collections.Allocator allocator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| geometry | The Segment geometry used to check overlap. This must be in world-space. |
| filter | The filter to control what results are returned. |
| allocator | The memory allocator to use for the results. This can only be [Allocator.Temp](Unity.Collections.Allocator.Temp.md), [Allocator.TempJob](Unity.Collections.Allocator.TempJob.md) or [Allocator.Persistent](Unity.Collections.Allocator.Persistent.md). |

### Returns

**NativeArray<WorldOverlapResult>**
The query overlap results. This NativeArray must be disposed of after use otherwise leaks will occur. The exception to this is if the array is empty.

### Description

Returns all shapes that overlap the provided Segment geometry.
See [SegmentGeometry](LowLevelPhysics2D.SegmentGeometry.md), [QueryFilter](LowLevelPhysics2D.PhysicsQuery.QueryFilter.md), [WorldOverlapResult](LowLevelPhysics2D.PhysicsQuery.WorldOverlapResult.md) and [Allocator](Unity.Collections.Allocator.md).

---

## Declaration

```csharp
public NativeArray<WorldOverlapResult> OverlapGeometry(LowLevelPhysics2D.ChainSegmentGeometry geometry,
LowLevelPhysics2D.PhysicsQuery.QueryFilter filter,
Unity.Collections.Allocator allocator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| geometry | The Chain-Segment geometry used to check overlap. This must be in world-space. |
| filter | The filter to control what results are returned. |
| allocator | The memory allocator to use for the results. This can only be [Allocator.Temp](Unity.Collections.Allocator.Temp.md), [Allocator.TempJob](Unity.Collections.Allocator.TempJob.md) or [Allocator.Persistent](Unity.Collections.Allocator.Persistent.md). |

### Returns

**NativeArray<WorldOverlapResult>**
The query overlap results. This NativeArray must be disposed of after use otherwise leaks will occur. The exception to this is if the array is empty.

### Description

Returns all shapes that overlap the provided Chain-Segment geometry.
See [ChainSegmentGeometry](LowLevelPhysics2D.ChainSegmentGeometry.md), [QueryFilter](LowLevelPhysics2D.PhysicsQuery.QueryFilter.md), [WorldOverlapResult](LowLevelPhysics2D.PhysicsQuery.WorldOverlapResult.md) and [Allocator](Unity.Collections.Allocator.md).
