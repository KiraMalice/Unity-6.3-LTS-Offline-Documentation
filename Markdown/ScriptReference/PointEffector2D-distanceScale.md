---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PointEffector2D-distanceScale.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PointEffector2D-distanceScale.html"
source_sha256: 9fd5d0aba9b8139b3554a4ebb2365cc0920b8fb5a61df1c0c7bd7e2d90c4e3e6
---

# [PointEffector2D](PointEffector2D.md).distanceScale

## Declaration

```csharp
public float distanceScale;
```

### Description

The scale applied to the calculated distance between source and target.

When the distance is calculated between source and target for distance-based force calculations (such as inverse-linear or inverse-squared), it is then scaled by this value. This changes the effective distance used, it does not change the actual distance in which the effector works, as that is always controlled by the collider.  
  
This can be useful when using very large or very small colliders, allowing you to shrink or expand the distance calculation, changing the magnitude of the force applied.
