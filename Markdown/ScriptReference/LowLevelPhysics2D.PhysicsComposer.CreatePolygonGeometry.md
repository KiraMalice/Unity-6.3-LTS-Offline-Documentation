---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsComposer.CreatePolygonGeometry.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsComposer.CreatePolygonGeometry.html"
source_sha256: 3f6a754bd72a6f84ba35af2e460d1e9f3c25ae549a20d1b70f3bf63425261b40
---

# [PhysicsComposer](LowLevelPhysics2D.PhysicsComposer.md).CreatePolygonGeometry

## Declaration

```csharp
public NativeArray<PolygonGeometry> CreatePolygonGeometry(Unity.Collections.Allocator allocator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| allocator | The memory allocator to use for the results. This can only be [Allocator.Temp](Unity.Collections.Allocator.Temp.md), [Allocator.TempJob](Unity.Collections.Allocator.TempJob.md) or [Allocator.Persistent](Unity.Collections.Allocator.Persistent.md). |

### Returns

**NativeArray<PolygonGeometry>**
A NativeArray containing the Polygon Geometry created from the composer. This NativeArray must be disposed of after use otherwise leaks will occur. The exception to this is if the array is empty.

### Description

Create [PolygonGeometry](LowLevelPhysics2D.PolygonGeometry.md) from the composition by iterating all the layers added to the composition in the layer order specified, applying each operation specified.
A limit is imposed on small vertex distances so be aware that this overload uses a vertex scale of [Vector2.one](Vector2-one.md) so consider using the overload which allows you to increase this if required.

---

## Declaration

```csharp
public NativeArray<PolygonGeometry> CreatePolygonGeometry(Vector2 vertexScale,
Unity.Collections.Allocator allocator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| vertexScale | The scaling to be applied to the composer vertices. |
| allocator | The memory allocator to use for the results. This can only be [Allocator.Temp](Unity.Collections.Allocator.Temp.md), [Allocator.TempJob](Unity.Collections.Allocator.TempJob.md) or [Allocator.Persistent](Unity.Collections.Allocator.Persistent.md). |

### Returns

**NativeArray<PolygonGeometry>**
A NativeArray containing the Polygon Geometry created from the composer. This NativeArray must be disposed of after use otherwise leaks will occur. The exception to this is if the array is empty.

### Description

Create [PolygonGeometry](LowLevelPhysics2D.PolygonGeometry.md) from the composition by iterating all the layers added to the composition in the layer order specified, applying each operation specified.
A limit is imposed on small vertex distances so it is recommended that scaling is applied here rather than on the returned geometry so geometry is not discarded due to it being invalid.

---

## Declaration

```csharp
public NativeArray<PolygonGeometry> CreatePolygonGeometry(Vector2 vertexScale,
float radius,
Unity.Collections.Allocator allocator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| vertexScale | The scaling to be applied to the composer vertices. |
| radius | The radius to apply to all generated polygons. Note that this will likely mean that the same polygon region defined by the vertices will not match. |
| allocator | The memory allocator to use for the results. This can only be [Allocator.Temp](Unity.Collections.Allocator.Temp.md), [Allocator.TempJob](Unity.Collections.Allocator.TempJob.md) or [Allocator.Persistent](Unity.Collections.Allocator.Persistent.md). |

### Returns

**NativeArray<PolygonGeometry>**
A NativeArray containing the Polygon Geometry created from the composer. This NativeArray must be disposed of after use otherwise leaks will occur. The exception to this is if the array is empty.

### Description

Create [PolygonGeometry](LowLevelPhysics2D.PolygonGeometry.md) from the composition by iterating all the layers added to the composition in the layer order specified, applying each operation specified.
A limit is imposed on small vertex distances so it is recommended that scaling is applied here rather than on the returned geometry so geometry is not discarded due to it being invalid.
