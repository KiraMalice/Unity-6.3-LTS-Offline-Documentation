---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PolygonGeometry.CreatePolygons.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PolygonGeometry.CreatePolygons.html"
source_sha256: 02ea39bcae558faf486fe03d6d02727d23e2dacea01a85588925c1e2f8770e3e
---

# [PolygonGeometry](LowLevelPhysics2D.PolygonGeometry.md).CreatePolygons

## Declaration

```csharp
public static NativeArray<PolygonGeometry> CreatePolygons(ReadOnlySpan<Vector2> vertices,
LowLevelPhysics2D.PhysicsTransform transform,
Unity.Collections.Allocator allocator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| vertices | The vertices to create the polygons from. |
| transform | The transform used to specify where the geometry is positioned. |
| allocator | The memory allocator to use for the results. This can only be [Allocator.Temp](Unity.Collections.Allocator.Temp.md), [Allocator.TempJob](Unity.Collections.Allocator.TempJob.md) or [Allocator.Persistent](Unity.Collections.Allocator.Persistent.md). |

### Returns

**NativeArray<PolygonGeometry>**
The created polygon geometries. This NativeArray must be disposed of after use otherwise leaks will occur. The exception to this is if the array is empty.

### Description

Create multiple [PolygonGeometry](LowLevelPhysics2D.PolygonGeometry.md) from a set of vertices.
The vertices are assumed to produce a closed loop but can describe a concave shape if required.
There must be at least 3 vertices.
A limit is imposed on small vertex distances so be aware that this overload uses a vertex scale of [Vector2.one](Vector2-one.md) so consider using the overload which allows you to increase this if required.

---

## Declaration

```csharp
public static NativeArray<PolygonGeometry> CreatePolygons(ReadOnlySpan<Vector2> vertices,
LowLevelPhysics2D.PhysicsTransform transform,
Vector2 vertexScale,
Unity.Collections.Allocator allocator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| vertices | The vertices to create the polygons from. |
| transform | The transform used to specify where the geometry is positioned. |
| vertexScale | The scaling to be applied to the vertices. |
| allocator | The memory allocator to use for the results. This can only be [Allocator.Temp](Unity.Collections.Allocator.Temp.md), [Allocator.TempJob](Unity.Collections.Allocator.TempJob.md) or [Allocator.Persistent](Unity.Collections.Allocator.Persistent.md). |

### Returns

**NativeArray<PolygonGeometry>**
The created polygon geometries. This NativeArray must be disposed of after use otherwise leaks will occur. The exception to this is if the array is empty.

### Description

Create multiple [PolygonGeometry](LowLevelPhysics2D.PolygonGeometry.md) from a set of vertices.
The vertices are assumed to produce a closed loop but can describe a concave shape if required.
There must be at least 3 vertices.
A limit is imposed on small vertex distances so it is recommended that scaling is applied here rather than on the returned geometry so geometry is not discarded due to it being invalid.

---

## Declaration

```csharp
public static NativeArray<PolygonGeometry> CreatePolygons(ReadOnlySpan<Vector2> vertices,
LowLevelPhysics2D.PhysicsTransform transform,
Vector2 vertexScale,
float radius,
bool useDelaunay,
Unity.Collections.Allocator allocator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| vertices | The vertices to create the polygons from. |
| transform | The transform used to specify where the geometry is positioned. |
| vertexScale | The scaling to be applied to the vertices. |
| radius | The radius to apply to all generated polygons. Note that this will likely mean that the same polygon region defined by the vertices will not match. |
| useDelaunay | Whether Delaunay tessellation will be used. |
| allocator | The memory allocator to use for the results. This can only be [Allocator.Temp](Unity.Collections.Allocator.Temp.md), [Allocator.TempJob](Unity.Collections.Allocator.TempJob.md) or [Allocator.Persistent](Unity.Collections.Allocator.Persistent.md). |

### Returns

**NativeArray<PolygonGeometry>**
The created polygon geometries. This NativeArray must be disposed of after use otherwise leaks will occur. The exception to this is if the array is empty.

### Description

Create multiple [PolygonGeometry](LowLevelPhysics2D.PolygonGeometry.md) from a set of vertices.
The vertices are assumed to produce a closed loop but can describe a concave shape if required.
There must be at least 3 vertices.
A limit is imposed on small vertex distances so it is recommended that scaling is applied here rather than on the returned geometry so geometry is not discarded due to it being invalid.
