---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BuoyancyEffector2D-flowAngle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BuoyancyEffector2D-flowAngle.html"
source_sha256: 7787c07e6cca3f465e053db0e5f171f215cd29609f38e87c660a2d3658ce7455
---

# [BuoyancyEffector2D](BuoyancyEffector2D.md).flowAngle

## Declaration

```csharp
public float flowAngle;
```

### Description

The angle of the force used to similate fluid flow.

Fluid flow can be defined to move in any direction with a specific magnitude and a random variation on that magnitude.  
  
This property defines the direction of the force to be applied with the size of the force defined by [flowMagnitude](BuoyancyEffector2D-flowMagnitude.md) and [flowVariation](BuoyancyEffector2D-flowVariation.md).  
  
The flow forces are applied to the center of any submerged region of a [Collider2D](Collider2D.md) so it will not produce any torque (rotation) if the [Collider2D](Collider2D.md) is fully submerged (fully below the [surfaceLevel](BuoyancyEffector2D-surfaceLevel.md)) but will produce torque if the [Collider2D](Collider2D.md) is partially submerged (overlapping the [surfaceLevel](BuoyancyEffector2D-surfaceLevel.md)).  
  
Additional resources: [flowMagnitude](BuoyancyEffector2D-flowMagnitude.md), [flowVariation](BuoyancyEffector2D-flowVariation.md).
