---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsComposer.ToPolygons.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsComposer.ToPolygons.html"
source_sha256: 1bd971d15bc8f4b04dac435cfcfb2d9160177331752f1bec065fad9af18c13d4
---

# [PhysicsComposer](LowLevelPhysics2D.PhysicsComposer.md).ToPolygons

## Declaration

```csharp
public static NativeArray<PolygonGeometry> ToPolygons(LowLevelPhysics2D.CircleGeometry geometry,
LowLevelPhysics2D.PhysicsTransform transform,
float curveStride,
Unity.Collections.Allocator allocator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| geometry | The geometry to convert to polygon geometry. |
| transform | The transform used to specify where the geometry is positioned. |
| curveStride | The curve stride only used when creating curves i.e. shapes with a non-zero radius. Lower values produce more vertices, larger values fewer vertices. The valid range is [PhysicsComposer.MinCurveStride](LowLevelPhysics2D.PhysicsComposer.MinCurveStride.md), 1.0]. |
| allocator | The memory allocator to use for the results. This can only be [Allocator.Temp](Unity.Collections.Allocator.Temp.md), [Allocator.TempJob](Unity.Collections.Allocator.TempJob.md) or [Allocator.Persistent](Unity.Collections.Allocator.Persistent.md). |

### Returns

**NativeArray<PolygonGeometry>**
The created polygon geometries. This NativeArray must be disposed of after use otherwise leaks will occur. The exception to this is if the array is empty.

### Description

Creates multiple [PolygonGeometry](LowLevelPhysics2D.PolygonGeometry.md) from the specified geometry.
A limit is imposed on small vertex distances so it is recommended that the geometry is scaled appropriately rather than on the returned geometry so geometry is not discarded due to it being invalid.

---

## Declaration

```csharp
public static NativeArray<PolygonGeometry> ToPolygons(LowLevelPhysics2D.CapsuleGeometry geometry,
LowLevelPhysics2D.PhysicsTransform transform,
float curveStride,
Unity.Collections.Allocator allocator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| geometry | The geometry to convert to polygon geometry. |
| transform | The transform used to specify where the geometry is positioned. |
| curveStride | The curve stride only used when creating curves i.e. shapes with a non-zero radius. Lower values produce more vertices, larger values fewer vertices. The valid range is [PhysicsComposer.MinCurveStride](LowLevelPhysics2D.PhysicsComposer.MinCurveStride.md), 1.0]. |
| allocator | The memory allocator to use for the results. This can only be [Allocator.Temp](Unity.Collections.Allocator.Temp.md), [Allocator.TempJob](Unity.Collections.Allocator.TempJob.md) or [Allocator.Persistent](Unity.Collections.Allocator.Persistent.md). |

### Returns

**NativeArray<PolygonGeometry>**
The created polygon geometries. This NativeArray must be disposed of after use otherwise leaks will occur. The exception to this is if the array is empty.

### Description

Creates multiple [PolygonGeometry](LowLevelPhysics2D.PolygonGeometry.md) from the specified geometry.
A limit is imposed on small vertex distances so it is recommended that the geometry is scaled appropriately rather than on the returned geometry so geometry is not discarded due to it being invalid.
