---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BuoyancyEffector2D-flowVariation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BuoyancyEffector2D-flowVariation.html"
source_sha256: 3c0477261bce920583e10e61117c181912b2b0eaa06ab9e15261b883f47d70bf
---

# [BuoyancyEffector2D](BuoyancyEffector2D.md).flowVariation

## Declaration

```csharp
public float flowVariation;
```

### Description

The random variation of the force used to similate fluid flow.

Fluid flow can be defined to move in any direction with a specific magnitude and a random variation on that magnitude.  
  
This property defines the random variation in addition to [flowMagnitude](BuoyancyEffector2D-flowMagnitude.md) of the force to be applied in the direction defined by [flowAngle](BuoyancyEffector2D-flowAngle.md).  
  
The flow forces are applied to the center of any submerged region of a [Collider2D](Collider2D.md) so it will not produce any torque (rotation) if the [Collider2D](Collider2D.md) is fully submerged (fully below the [surfaceLevel](BuoyancyEffector2D-surfaceLevel.md)) but will produce torque if the [Collider2D](Collider2D.md) is partially submerged (overlapping the [surfaceLevel](BuoyancyEffector2D-surfaceLevel.md)).  
  
Additional resources: [flowAngle](BuoyancyEffector2D-flowAngle.md), [flowMagnitude](BuoyancyEffector2D-flowMagnitude.md).
