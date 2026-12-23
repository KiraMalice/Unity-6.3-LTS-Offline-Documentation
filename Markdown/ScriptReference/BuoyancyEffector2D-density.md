---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BuoyancyEffector2D-density.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BuoyancyEffector2D-density.html"
source_sha256: a98583c3b3288b3da4282f681bb7d52162ff3673b7c9a0d41bff9e696cfa1a28
---

# [BuoyancyEffector2D](BuoyancyEffector2D.md).density

## Declaration

```csharp
public float density;
```

### Description

The density of the fluid used to calculate the buoyancy forces.

Buoyancy forces are calculated by comparing the density of the effector to the [Collider2D.density](Collider2D-density.md) of the [Collider2D](Collider2D.md). If the collider is less dense than the effector then the collider will float i.e. become more buoyant. If the collider is more dense than the effector then the collider will sink i.e. become less buoyant. If the collider is equally dense as the effector then there is no buoyancy forces applied and the collider will neither float or sink.  
  
Note that the [Collider2D.density](Collider2D-density.md) can only be set when [Rigidbody2D.useAutoMass](Rigidbody2D-useAutoMass.md) is true. This provides the ability to fine-tune the collider density versus the effector density. If this is not required then [Rigidbody2D.useAutoMass](Rigidbody2D-useAutoMass.md) can be set to false in which case the [Collider2D.density](Collider2D-density.md) is fixed at 1 therefore an effector density more than this will cause the collider to float whereas an effector density less than this will cause the collider to sink.
