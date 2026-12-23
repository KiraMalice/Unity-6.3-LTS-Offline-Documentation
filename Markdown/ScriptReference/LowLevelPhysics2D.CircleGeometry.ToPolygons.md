---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.CircleGeometry.ToPolygons.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.CircleGeometry.ToPolygons.html"
source_sha256: d07eb16cca478b4deece186d80e22b03bb5ebd0104e7d9e357d5de6bbe6bd53a
---

# [CircleGeometry](LowLevelPhysics2D.CircleGeometry.md).ToPolygons

## Declaration

```csharp
public NativeArray<PolygonGeometry> ToPolygons(LowLevelPhysics2D.PhysicsTransform transform,
float curveStride,
Unity.Collections.Allocator allocator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| transform | The transform used to specify where the geometry is positioned. |
| curveStride | The curve stride used when creating curves, in radians. Valid range is [PhysicsComposer.MinCurveStride](LowLevelPhysics2D.PhysicsComposer.MinCurveStride.md), 1.0]. |
| allocator | The memory allocator to use for the results. This can only be [Allocator.Temp](Unity.Collections.Allocator.Temp.md), [Allocator.TempJob](Unity.Collections.Allocator.TempJob.md) or [Allocator.Persistent](Unity.Collections.Allocator.Persistent.md). |

### Returns

**NativeArray<PolygonGeometry>**
The created polygon geometries. This NativeArray must be disposed of after use otherwise leaks will occur. The exception to this is if the array is empty.

### Description

Creates multiple [PolygonGeometry](LowLevelPhysics2D.PolygonGeometry.md) from the geometry.
A limit is imposed on small vertex distances so it is recommended that the geometry is scaled appropriately rather than on the returned geometry so geometry is not discarded due to it being invalid.
