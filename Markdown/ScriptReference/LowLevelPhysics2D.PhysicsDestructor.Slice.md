---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsDestructor.Slice.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsDestructor.Slice.html"
source_sha256: da0558fa37d5e548a6df20cc4fa9b96e507b4d52fb117821bef8f4acd2770297
---

# [PhysicsDestructor](LowLevelPhysics2D.PhysicsDestructor.md).Slice

## Declaration

```csharp
public static LowLevelPhysics2D.PhysicsDestructor.SliceResult Slice(LowLevelPhysics2D.PhysicsDestructor.FragmentGeometry target,
Vector2 origin,
Vector2 translation,
Unity.Collections.Allocator allocator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| target | The target geometry to slice. There must be at least a single geometry element. Any target polygons with a non-zero radius will be ignored. |
| origin | The start of the ray slice line. |
| translation | The translation relative to the origin of the slice ray. This must have a non-zero magnitude. |
| allocator | The memory allocator to use for the results. This can only be [Allocator.Temp](Unity.Collections.Allocator.Temp.md), [Allocator.TempJob](Unity.Collections.Allocator.TempJob.md) or [Allocator.Persistent](Unity.Collections.Allocator.Persistent.md). |

### Returns

**SliceResult**
The slice results. The transform returned here is the one provided in the target geometry. These results must be disposed of after use otherwise leaks will occur.

### Description

Slice the specified target geometry using the specified slice line.  
  
 The target geometry is sliced using the specified ray as defined by and .
The specified line segment and are extended to infinity and so defines a 2D intersection plane.
All valid target geometry will returned in either the [PhysicsDestructor.SliceResult.leftGeometry](LowLevelPhysics2D.PhysicsDestructor.SliceResult-leftGeometry.md) or [PhysicsDestructor.SliceResult.rightGeometry](LowLevelPhysics2D.PhysicsDestructor.SliceResult-rightGeometry.md) depending on its side of the line (sliced or not).
Left and Right are defined as "looking" along the ray in the direction defined by with Left being anything to the left of the ray and Right being anything to the right of the ray.
See [SliceResult](LowLevelPhysics2D.PhysicsDestructor.SliceResult.md).
