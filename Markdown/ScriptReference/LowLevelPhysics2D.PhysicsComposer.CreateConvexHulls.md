---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsComposer.CreateConvexHulls.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsComposer.CreateConvexHulls.html"
source_sha256: a587a95e8b68c1d9310f4997a0d30b45ba7bd12e74f7c0e5ebfca125ff3581fe
---

# [PhysicsComposer](LowLevelPhysics2D.PhysicsComposer.md).CreateConvexHulls

## Declaration

```csharp
public NativeArray<ConvexHull> CreateConvexHulls(Unity.Collections.Allocator allocator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| allocator | The memory allocator to use for the results. This can only be [Allocator.Temp](Unity.Collections.Allocator.Temp.md), [Allocator.TempJob](Unity.Collections.Allocator.TempJob.md) or [Allocator.Persistent](Unity.Collections.Allocator.Persistent.md). |

### Returns

**NativeArray<ConvexHull>**
A NativeArray containing the Polygon Geometry convex hull created from the composer. This NativeArray must be disposed of after use otherwise leaks will occur. The exception to this is if the array is empty.

### Description

Create [ConvexHull](LowLevelPhysics2D.PolygonGeometry.ConvexHull.md) from the composition by iterating all the layers added to the composition in the layer order specified, applying each operation specified.
A default vertex scale of [Vector2.one](Vector2-one.md) is used here.

---

## Declaration

```csharp
public NativeArray<ConvexHull> CreateConvexHulls(Vector2 vertexScale,
Unity.Collections.Allocator allocator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| vertexScale | The scaling to be applied to the composer vertices. |
| allocator | The memory allocator to use for the results. This can only be [Allocator.Temp](Unity.Collections.Allocator.Temp.md), [Allocator.TempJob](Unity.Collections.Allocator.TempJob.md) or [Allocator.Persistent](Unity.Collections.Allocator.Persistent.md). |

### Returns

**NativeArray<ConvexHull>**
A NativeArray containing the Polygon Geometry convex hull created from the composer. This NativeArray must be disposed of after use otherwise leaks will occur. The exception to this is if the array is empty.

### Description

Create [ConvexHull](LowLevelPhysics2D.PolygonGeometry.ConvexHull.md) from the composition by iterating all the layers added to the composition in the layer order specified, applying each operation specified.
