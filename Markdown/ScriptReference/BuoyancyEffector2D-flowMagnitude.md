---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BuoyancyEffector2D-flowMagnitude.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BuoyancyEffector2D-flowMagnitude.html"
source_sha256: 07fab19489fd5760ff1280aa3f15aebc3943659b1af798eb66525d3bfb4b8cbd
---

# [BuoyancyEffector2D](BuoyancyEffector2D.md).flowMagnitude

## Declaration

```csharp
public float flowMagnitude;
```

### Description

The magnitude of the force used to similate fluid flow.

Fluid flow can be defined to move in any direction with a specific magnitude and a random variation on that magnitude.  
  
This property defines the size of the force to be applied in the direction defined by [flowAngle](BuoyancyEffector2D-flowAngle.md). This magnitude can be randomly varied by using [flowVariation](BuoyancyEffector2D-flowVariation.md).  
  
The flow forces are applied to the center of any submerged region of a [Collider2D](Collider2D.md) so it will not produce any torque (rotation) if the [Collider2D](Collider2D.md) is fully submerged (fully below the [surfaceLevel](BuoyancyEffector2D-surfaceLevel.md)) but will produce torque if the [Collider2D](Collider2D.md) is partially submerged (overlapping the [surfaceLevel](BuoyancyEffector2D-surfaceLevel.md)).  
  
Additional resources: [flowAngle](BuoyancyEffector2D-flowAngle.md), [flowVariation](BuoyancyEffector2D-flowVariation.md).
