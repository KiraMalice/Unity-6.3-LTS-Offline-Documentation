---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsBody.CreateShapeBatch.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsBody.CreateShapeBatch.html"
source_sha256: d8a2f065d66d852868c1cd310b31e256dab77531e04248885ac7f505a637638c
---

# [PhysicsBody](LowLevelPhysics2D.PhysicsBody.md).CreateShapeBatch

## Declaration

```csharp
public NativeArray<PhysicsShape> CreateShapeBatch(ReadOnlySpan<CircleGeometry> geometry,
LowLevelPhysics2D.PhysicsShapeDefinition definition,
Unity.Collections.Allocator allocator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| geometry | The shape geometry to use. |
| definition | The shape definition to use. |
| allocator | The memory allocator to use for the results. This can only be [Allocator.Temp](Unity.Collections.Allocator.Temp.md), [Allocator.TempJob](Unity.Collections.Allocator.TempJob.md) or [Allocator.Persistent](Unity.Collections.Allocator.Persistent.md). |

### Returns

**NativeArray<PhysicsShape>**
The created shapes. This NativeArray must be disposed of after use otherwise leaks will occur. The exception to this is if the array is empty.

### Description

Create a batch of Circle shapes attached to this body.

---

## Declaration

```csharp
public NativeArray<PhysicsShape> CreateShapeBatch(ReadOnlySpan<PolygonGeometry> geometry,
LowLevelPhysics2D.PhysicsShapeDefinition definition,
Unity.Collections.Allocator allocator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| geometry | The shape geometry to use. |
| definition | The shape definition to use. |
| allocator | The memory allocator to use for the results. This can only be [Allocator.Temp](Unity.Collections.Allocator.Temp.md), [Allocator.TempJob](Unity.Collections.Allocator.TempJob.md) or [Allocator.Persistent](Unity.Collections.Allocator.Persistent.md). |

### Returns

**NativeArray<PhysicsShape>**
The created shapes. This NativeArray must be disposed of after use otherwise leaks will occur. The exception to this is if the array is empty.

### Description

Create a batch of Polygon shapes attached to this body.

---

## Declaration

```csharp
public NativeArray<PhysicsShape> CreateShapeBatch(ReadOnlySpan<CapsuleGeometry> geometry,
LowLevelPhysics2D.PhysicsShapeDefinition definition,
Unity.Collections.Allocator allocator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| geometry | The shape geometry to use. |
| definition | The shape definition to use. |
| allocator | The memory allocator to use for the results. This can only be [Allocator.Temp](Unity.Collections.Allocator.Temp.md), [Allocator.TempJob](Unity.Collections.Allocator.TempJob.md) or [Allocator.Persistent](Unity.Collections.Allocator.Persistent.md). |

### Returns

**NativeArray<PhysicsShape>**
The created shapes. This NativeArray must be disposed of after use otherwise leaks will occur. The exception to this is if the array is empty.

### Description

Create a batch of Capsule shapes attached to this body.

---

## Declaration

```csharp
public NativeArray<PhysicsShape> CreateShapeBatch(ReadOnlySpan<SegmentGeometry> geometry,
LowLevelPhysics2D.PhysicsShapeDefinition definition,
Unity.Collections.Allocator allocator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| geometry | The shape geometry to use. |
| definition | The shape definition to use. |
| allocator | The memory allocator to use for the results. This can only be [Allocator.Temp](Unity.Collections.Allocator.Temp.md), [Allocator.TempJob](Unity.Collections.Allocator.TempJob.md) or [Allocator.Persistent](Unity.Collections.Allocator.Persistent.md). |

### Returns

**NativeArray<PhysicsShape>**
The created shapes. This NativeArray must be disposed of after use otherwise leaks will occur. The exception to this is if the array is empty.

### Description

Create a batch of Segment shapes attached to this body.

---

## Declaration

```csharp
public NativeArray<PhysicsShape> CreateShapeBatch(ReadOnlySpan<ChainSegmentGeometry> geometry,
LowLevelPhysics2D.PhysicsShapeDefinition definition,
Unity.Collections.Allocator allocator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| geometry | The shape geometry to use. |
| definition | The shape definition to use. |
| allocator | The memory allocator to use for the results. This can only be [Allocator.Temp](Unity.Collections.Allocator.Temp.md), [Allocator.TempJob](Unity.Collections.Allocator.TempJob.md) or [Allocator.Persistent](Unity.Collections.Allocator.Persistent.md). |

### Returns

**NativeArray<PhysicsShape>**
The created shapes. This NativeArray must be disposed of after use otherwise leaks will occur. The exception to this is if the array is empty.

### Description

Create a batch of Chain Segment shapes attached to this body.
