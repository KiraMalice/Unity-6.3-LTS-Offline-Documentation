---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsDestructor.Fragment.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsDestructor.Fragment.html"
source_sha256: 49e986c9e48e19c42b5964de39bbb0b344e8b22f2d65389a03a295fd96d979c5
---

# [PhysicsDestructor](LowLevelPhysics2D.PhysicsDestructor.md).Fragment

## Declaration

```csharp
public static LowLevelPhysics2D.PhysicsDestructor.FragmentResult Fragment(LowLevelPhysics2D.PhysicsDestructor.FragmentGeometry target,
ReadOnlySpan<Vector2> fragmentPoints,
Unity.Collections.Allocator allocator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| target | The target geometry to fragment. There must be at least a single geometry element. Any target polygons with a non-zero radius will be ignored. |
| fragmentPoints | The world-space fragment points used to define fragment regions. The number of fragment points must be greater than 1. |
| allocator | The memory allocator to use for the results. This can only be [Allocator.Temp](Unity.Collections.Allocator.Temp.md), [Allocator.TempJob](Unity.Collections.Allocator.TempJob.md) or [Allocator.Persistent](Unity.Collections.Allocator.Persistent.md). |

### Returns

**FragmentResult**
The fragment results. These results must be disposed of after use otherwise leaks will occur.

### Description

Fragment the specified target geometry using the specified fragment points.
The fragment points define areas where polygon fragments will be produced from the target geometry.
If the resulting polygon fragments have more polygon vertices than can fit into a single [PolygonGeometry](LowLevelPhysics2D.PolygonGeometry.md) then the fragment will be split into
multiple polygon fragments. The maximum number of vertices a single polygon fragment can have is defined by [PhysicsConstants.MaxPolygonVertices](LowLevelPhysics2D.PhysicsConstants.MaxPolygonVertices.md).
If even a single fragment point overlaps the target geometry then all results will be returned in [PhysicsDestructor.FragmentResult.brokenGeometry](LowLevelPhysics2D.PhysicsDestructor.FragmentResult-brokenGeometry.md).
If none of the fragment points overlap the target geometry then all the results will be returned in [PhysicsDestructor.FragmentResult.unbrokenGeometry](LowLevelPhysics2D.PhysicsDestructor.FragmentResult-unbrokenGeometry.md).
See [FragmentResult](LowLevelPhysics2D.PhysicsDestructor.FragmentResult.md).

---

## Declaration

```csharp
public static LowLevelPhysics2D.PhysicsDestructor.FragmentResult Fragment(LowLevelPhysics2D.PhysicsDestructor.FragmentGeometry target,
LowLevelPhysics2D.PhysicsDestructor.FragmentGeometry mask,
ReadOnlySpan<Vector2> fragmentPoints,
Unity.Collections.Allocator allocator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| target | The target geometry to fragment. There must be at least a single geometry element. Any target polygons with a non-zero radius will be ignored. |
| mask | The mask geometry that will be used to clip the target geometry. There must be at least a single geometry element. Any mask polygons with a non-zero radius will be ignored. |
| fragmentPoints | The world-space fragment points used to define fragment regions. The number of fragment points must be greater than 1. |
| allocator | The memory allocator to use for the results. This can only be [Allocator.Temp](Unity.Collections.Allocator.Temp.md), [Allocator.TempJob](Unity.Collections.Allocator.TempJob.md) or [Allocator.Persistent](Unity.Collections.Allocator.Persistent.md). |

### Returns

**FragmentResult**
The fragment results. The transform returned here is the one provided in the target geometry. These results must be disposed of after use otherwise leaks will occur.

### Description

Fragment the specified mask geometry using the specified fragment points, after the target geometry has the mask (carving) geometry removed from it.  
  
 The target geometry is first clipped with the mask geometry using a [PhysicsComposer.Operation.NOT](LowLevelPhysics2D.PhysicsComposer.Operation.NOT.md) operation. The resulting target geometry is returned in [PhysicsDestructor.FragmentResult.unbrokenGeometry](LowLevelPhysics2D.PhysicsDestructor.FragmentResult-unbrokenGeometry.md).
The mask geometry is then clipped with the original target geometry using an [PhysicsComposer.Operation.AND](LowLevelPhysics2D.PhysicsComposer.Operation.AND.md) operation. If the clipped mask produces no geometry then no results are returned in [PhysicsDestructor.FragmentResult.brokenGeometry](LowLevelPhysics2D.PhysicsDestructor.FragmentResult-brokenGeometry.md).
The fragment points define areas where polygon fragments will be produced from the clipped masked geometry. The resulting polygon fragments are returned in [PhysicsDestructor.FragmentResult.brokenGeometry](LowLevelPhysics2D.PhysicsDestructor.FragmentResult-brokenGeometry.md).
If the resulting polygon fragments have more polygon vertices than can fit into a single [PolygonGeometry](LowLevelPhysics2D.PolygonGeometry.md) then the fragment will be split into
multiple polygon fragments. The maximum number of vertices a single polygon fragment can have is defined by [PhysicsConstants.MaxPolygonVertices](LowLevelPhysics2D.PhysicsConstants.MaxPolygonVertices.md).
See [FragmentResult](LowLevelPhysics2D.PhysicsDestructor.FragmentResult.md).
