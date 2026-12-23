---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BuoyancyEffector2D-linearDamping.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BuoyancyEffector2D-linearDamping.html"
source_sha256: 84b3f685cdb2b18df7ab6b1f945ce3e8e9c975054becfe449cf9bb77fc794f86
---

# [BuoyancyEffector2D](BuoyancyEffector2D.md).linearDamping

## Declaration

```csharp
public float linearDamping;
```

### Description

A force applied to slow linear movement of any [Collider2D](Collider2D.md) in contact with the effector.

Linear damping provides the ability to slow [Collider2D](Collider2D.md) in contact with the effector. Increasing the linear damping simulates an increasingly viscous fluid making it harder for colliders to move through it.  
  
It is similar to ::Rigidbody2D::linearDamping but is more complex in that damping is applied not only as a function of velocity but also takes into account the [Collider2D](Collider2D.md) submerged area. The damping force is applied to the center of the submerged area and therefore can generate torque i.e. make the object rotate.
