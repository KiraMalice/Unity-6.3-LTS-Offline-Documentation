---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsComposer.CreateChainGeometry.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsComposer.CreateChainGeometry.html"
source_sha256: 241c888a243ddf05e2ae30c4f72780cffceeba2f90cd5ceef931f0ad4723024a
---

# [PhysicsComposer](LowLevelPhysics2D.PhysicsComposer.md).CreateChainGeometry

## Declaration

```csharp
public NativeArray<ChainGeometry> CreateChainGeometry(out NativeArray<Vector2> vertices,
Unity.Collections.Allocator allocator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| vertices | The total set of vertices that the chain geometry uses. This must be disposed. |
| allocator | The memory allocator to use for the results. This can only be [Allocator.Temp](Unity.Collections.Allocator.Temp.md), [Allocator.TempJob](Unity.Collections.Allocator.TempJob.md) or [Allocator.Persistent](Unity.Collections.Allocator.Persistent.md). |

### Returns

**NativeArray<ChainGeometry>**
A NativeArray containing the Chain Geometry created from the composer. This NativeArray must be disposed of after use otherwise leaks will occur. The exception to this is if the array is empty.

### Description

Create [ChainGeometry](LowLevelPhysics2D.ChainGeometry.md) from the composition by iterating all the layers added to the composition in the layer order specified, applying each operation specified.
A limit is imposed on small vertex distances so be aware that this overload uses a vertex scale of [Vector2.one](Vector2-one.md) so consider using the overload which allows you to increase this if required.

---

## Declaration

```csharp
public NativeArray<ChainGeometry> CreateChainGeometry(out NativeArray<Vector2> vertices,
Vector2 vertexScale,
Unity.Collections.Allocator allocator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| vertices | The total set of vertices that the chain geometry uses. This must be disposed. |
| vertexScale | The scaling to be applied to the composer vertices. |
| allocator | The memory allocator to use for the results. This can only be [Allocator.Temp](Unity.Collections.Allocator.Temp.md), [Allocator.TempJob](Unity.Collections.Allocator.TempJob.md) or [Allocator.Persistent](Unity.Collections.Allocator.Persistent.md). |

### Returns

**NativeArray<ChainGeometry>**
A NativeArray containing the Chain Geometry created from the composer. This NativeArray must be disposed of after use otherwise leaks will occur. The exception to this is if the array is empty.

### Description

Create [ChainGeometry](LowLevelPhysics2D.ChainGeometry.md) from the composition by iterating all the layers added to the composition in the layer order specified, applying each operation specified.
A limit is imposed on small vertex distances so it is recommended that scaling is applied here rather than on the returned geometry so geometry is not discarded due to it being invalid.
