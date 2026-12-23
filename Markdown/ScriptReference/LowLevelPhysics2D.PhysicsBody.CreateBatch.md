---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsBody.CreateBatch.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsBody.CreateBatch.html"
source_sha256: cfe33d8f2b7e7165d3abc6bb316dc9b95adc1cb60c2320a1a9907ce60674ea67
---

# [PhysicsBody](LowLevelPhysics2D.PhysicsBody.md).CreateBatch

## Declaration

```csharp
public static NativeArray<PhysicsBody> CreateBatch(LowLevelPhysics2D.PhysicsWorld world,
LowLevelPhysics2D.PhysicsBodyDefinition definition,
int bodyCount,
Unity.Collections.Allocator allocator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| world | The world to create the bodies in. |
| definition | The body definition to use for all bodies. |
| bodyCount | The number of bodies to create. |
| allocator | The memory allocator to use for the results. This can only be [Allocator.Temp](Unity.Collections.Allocator.Temp.md), [Allocator.TempJob](Unity.Collections.Allocator.TempJob.md) or [Allocator.Persistent](Unity.Collections.Allocator.Persistent.md). |

### Returns

**NativeArray<PhysicsBody>**
The created bodies. This NativeArray must be disposed of after use otherwise leaks will occur. The exception to this is if the array is empty.

### Description

Create a batch of bodies in the specified world.

---

## Declaration

```csharp
public static NativeArray<PhysicsBody> CreateBatch(LowLevelPhysics2D.PhysicsWorld world,
ReadOnlySpan<PhysicsBodyDefinition> definitions,
Unity.Collections.Allocator allocator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| world | The world to create the bodies in. |
| definitions | The definitions used to create the bodies. The number of bodies produced is implicitly controlled by the number of definitions in this span. |
| allocator | The memory allocator to use for the results. This can only be [Allocator.Temp](Unity.Collections.Allocator.Temp.md), [Allocator.TempJob](Unity.Collections.Allocator.TempJob.md) or [Allocator.Persistent](Unity.Collections.Allocator.Persistent.md). |

### Returns

**NativeArray<PhysicsBody>**
The created bodies. This NativeArray must be disposed of after use otherwise leaks will occur. The exception to this is if the array is empty.

### Description

Create a batch of bodies in the specified world.
