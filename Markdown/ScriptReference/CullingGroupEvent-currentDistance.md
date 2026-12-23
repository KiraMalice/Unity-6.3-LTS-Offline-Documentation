---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CullingGroupEvent-currentDistance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CullingGroupEvent-currentDistance.html"
source_sha256: a0ad4b831d9481b158c3f913827086604f2d718fa862c2138ffcf6505d76c995
---

# [CullingGroupEvent](CullingGroupEvent.md).currentDistance

## Declaration

```csharp
public int currentDistance;
```

### Description

The current distance band index of the sphere, after the most recent culling pass.

Note that this value will range from 0 to the length of the distance array passed to [CullingGroup.SetBoundingDistances](CullingGroup.SetBoundingDistances.md) *inclusive*, as each bounding distance in the array is an upper bound for that index.  
  
For example, given bounding distances [10, 20, 30], the first band (index 0) is spheres that are between 0 and 10 units away from the reference point, the second band (index 1) is spheres between 10 and 20 units away from the reference point, the third band (index 2) is spheres between 20 and 30 units from the reference point, and the implicit fourth band (index 3) is spheres beyond 30 units from the reference point.
