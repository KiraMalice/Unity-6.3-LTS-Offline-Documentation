---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlatformEffector2D-sideAngleVariance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlatformEffector2D-sideAngleVariance.html"
source_sha256: 4a158bac24b047ea1d7fa3db1b37cc15bcae209443fabf9e5ae41f824125df31
---

**Removed**

# [PlatformEffector2D](PlatformEffector2D.md).sideAngleVariance

## Declaration

```csharp
Obsolete 

public float sideAngleVariance;
```

### Description

The angle variance centered on the sides of the platform. Zero angle only matches sides 90-degree to the platform "top".

Increasing the`sideAngleVariance` allows the definition of what is a "side" to be expanded beyond the surfaces perpendicular to the platform "top". For instance, if the [Effector2D](Effector2D.md) source was a [CircleCollider2D](CircleCollider2D.md) then the sides could be set to an arc on either side of the circle.  
  
Additional resources: [sideBounce](PlatformEffector2D-sideBounce.md), [sideFriction](PlatformEffector2D-sideFriction.md).
