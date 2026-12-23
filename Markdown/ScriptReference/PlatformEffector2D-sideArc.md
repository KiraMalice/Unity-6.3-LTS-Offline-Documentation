---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlatformEffector2D-sideArc.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlatformEffector2D-sideArc.html"
source_sha256: dc2b8ac15df100e9a4782966abf5d58e319ce27ab2f6538b2ee83e0f805dd526
---

# [PlatformEffector2D](PlatformEffector2D.md).sideArc

## Declaration

```csharp
public float sideArc;
```

### Description

The angle of an arc that defines the sides of the platform centered on the local 'left' and 'right' of the effector. Any collision normals within this arc are considered for the 'side' behaviours.

Any collision normal with an angle within this arc is always considered for the optional side behaviours, whereas everything outside this arc is never considered for side behaviours.  
  
The default defines an arc that includes local vertical edges i.e. typical side edges. Setting the arc to its maximum of 180 degrees results in all collision normals being considered for the optional side behaviours. Setting the arc to its minimum of 0 degrees results in no collision normals being considered for the optional side behaviours.  
  
Additional resources: [useSideBounce](PlatformEffector2D-useSideBounce.md), [useSideFriction](PlatformEffector2D-useSideFriction.md).
