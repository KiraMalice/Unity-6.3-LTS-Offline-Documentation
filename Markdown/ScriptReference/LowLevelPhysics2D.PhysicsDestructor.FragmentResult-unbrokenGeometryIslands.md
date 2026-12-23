---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsDestructor.FragmentResult-unbrokenGeometryIslands.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsDestructor.FragmentResult-unbrokenGeometryIslands.html"
source_sha256: 49556ba255597c36c1bf1d50ed69d8cf792ce8e94d74b73449ab581fb67aa818
---

# [PhysicsDestructor.FragmentResult](LowLevelPhysics2D.PhysicsDestructor.FragmentResult.md).unbrokenGeometryIslands

## Declaration

```csharp
public NativeArray<RangeInt> unbrokenGeometryIslands;
```

### Description

The geometry islands indicating how polygons are connected together.
Each generated polygon belongs to a unique island defining a set of polygons that are connected together as they share edges.
The array returned contains a series of ranges where each range is a unique connected island where the range indicates both the start index and length of the original polygon indices.
The number of discovered unique islands is defined by the size of the returned array.  
  
 This is only populated when fragmenting with a mask with [PhysicsDestructor.Fragment](LowLevelPhysics2D.PhysicsDestructor.Fragment.md); otherwise it returns an empty array.
