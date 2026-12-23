---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsShape.CreateShapeBatch.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsShape.CreateShapeBatch.html"
source_sha256: 9f709c46bbc8ac94a56873f0876307e00b1c7527a295ec494ba1552d3cb5551d
---

# [PhysicsShape](LowLevelPhysics2D.PhysicsShape.md).CreateShapeBatch

## Declaration

```csharp
public static NativeArray<PhysicsShape> CreateShapeBatch(LowLevelPhysics2D.PhysicsBody body,
ReadOnlySpan<CircleGeometry> geometry,
LowLevelPhysics2D.PhysicsShapeDefinition definition,
Unity.Collections.Allocator allocator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| body | The body to attach the shape to. |
| geometry | The shape geometry to use. |
| definition | The shape definition to use. |
| allocator | The memory allocator to use for the results. This can only be [Allocator.Temp](Unity.Collections.Allocator.Temp.md), [Allocator.TempJob](Unity.Collections.Allocator.TempJob.md) or [Allocator.Persistent](Unity.Collections.Allocator.Persistent.md). |

### Returns

**NativeArray<PhysicsShape>**
The created shapes. This NativeArray must be disposed of after use otherwise leaks will occur. The exception to this is if the array is empty.

### Description

Create a batch of Circle shapes attached to the specified body.

---

## Declaration

```csharp
public static NativeArray<PhysicsShape> CreateShapeBatch(LowLevelPhysics2D.PhysicsBody body,
ReadOnlySpan<PolygonGeometry> geometry,
LowLevelPhysics2D.PhysicsShapeDefinition definition,
Unity.Collections.Allocator allocator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| body | The body to attach the shape to. |
| geometry | The shape geometry to use. |
| definition | The shape definition to use. |
| allocator | The memory allocator to use for the results. This can only be [Allocator.Temp](Unity.Collections.Allocator.Temp.md), [Allocator.TempJob](Unity.Collections.Allocator.TempJob.md) or [Allocator.Persistent](Unity.Collections.Allocator.Persistent.md). |

### Returns

**NativeArray<PhysicsShape>**
The created shapes. This NativeArray must be disposed of after use otherwise leaks will occur. The exception to this is if the array is empty.

### Description

Create a batch of Polygon shapes attached to the specified body.

---

## Declaration

```csharp
public static NativeArray<PhysicsShape> CreateShapeBatch(LowLevelPhysics2D.PhysicsBody body,
ReadOnlySpan<CapsuleGeometry> geometry,
LowLevelPhysics2D.PhysicsShapeDefinition definition,
Unity.Collections.Allocator allocator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| body | The body to attach the shape to. |
| geometry | The shape geometry to use. |
| definition | The shape definition to use. |
| allocator | The memory allocator to use for the results. This can only be [Allocator.Temp](Unity.Collections.Allocator.Temp.md), [Allocator.TempJob](Unity.Collections.Allocator.TempJob.md) or [Allocator.Persistent](Unity.Collections.Allocator.Persistent.md). |

### Returns

**NativeArray<PhysicsShape>**
The created shapes. This NativeArray must be disposed of after use otherwise leaks will occur. The exception to this is if the array is empty.

### Description

Create a batch of Capsule shapes attached to the specified body.

---

## Declaration

```csharp
public static NativeArray<PhysicsShape> CreateShapeBatch(LowLevelPhysics2D.PhysicsBody body,
ReadOnlySpan<SegmentGeometry> geometry,
LowLevelPhysics2D.PhysicsShapeDefinition definition,
Unity.Collections.Allocator allocator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| body | The body to attach the shape to. |
| geometry | The shape geometry to use. |
| definition | The shape definition to use. |
| allocator | The memory allocator to use for the results. This can only be [Allocator.Temp](Unity.Collections.Allocator.Temp.md), [Allocator.TempJob](Unity.Collections.Allocator.TempJob.md) or [Allocator.Persistent](Unity.Collections.Allocator.Persistent.md). |

### Returns

**NativeArray<PhysicsShape>**
The created shapes. This NativeArray must be disposed of after use otherwise leaks will occur. The exception to this is if the array is empty.

### Description

Create a batch of Segment shapes attached to the specified body.

---

## Declaration

```csharp
public static NativeArray<PhysicsShape> CreateShapeBatch(LowLevelPhysics2D.PhysicsBody body,
ReadOnlySpan<ChainSegmentGeometry> geometry,
LowLevelPhysics2D.PhysicsShapeDefinition definition,
Unity.Collections.Allocator allocator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| body | The body to attach the shape to. |
| geometry | The shape geometry to use. |
| definition | The shape definition to use. |
| allocator | The memory allocator to use for the results. This can only be [Allocator.Temp](Unity.Collections.Allocator.Temp.md), [Allocator.TempJob](Unity.Collections.Allocator.TempJob.md) or [Allocator.Persistent](Unity.Collections.Allocator.Persistent.md). |

### Returns

**NativeArray<PhysicsShape>**
The created shapes. This NativeArray must be disposed of after use otherwise leaks will occur. The exception to this is if the array is empty.

### Description

Create a batch of Chain Segment shapes attached to the specified body.
