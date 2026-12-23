---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BuoyancyEffector2D-angularDamping.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BuoyancyEffector2D-angularDamping.html"
source_sha256: f8cf2d8ee5e993d9958db78f7213ea4d07c1938e096897078cd5ede6deee17c3
---

# [BuoyancyEffector2D](BuoyancyEffector2D.md).angularDamping

## Declaration

```csharp
public float angularDamping;
```

### Description

A force applied to slow angular movement of any [Collider2D](Collider2D.md) in contact with the effector.

Angular damping provides the ability to slow [Collider2D](Collider2D.md) in contact with the effector. Increasing the angular damping simulates an increasingly viscous fluid making it harder for colliders to rotate within it.  
  
It is similar to ::Rigidbody2D::angularDamping but is more complex in that damping is applied not only as a function of velocity but also takes into account the [Collider2D](Collider2D.md) submerged area.
