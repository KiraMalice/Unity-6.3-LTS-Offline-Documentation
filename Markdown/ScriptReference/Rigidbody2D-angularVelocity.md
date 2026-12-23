---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody2D-angularVelocity.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody2D-angularVelocity.html"
source_sha256: 198caf1bccad8c190c8e30211a627ec59a315931b88e0934862b078addb9de19
---

# [Rigidbody2D](Rigidbody2D.md).angularVelocity

## Declaration

```csharp
public float angularVelocity;
```

### Description

Angular velocity in degrees per second.

A Rigidbody2D can only rotate around one axis (the Z axis) so the angular velocity is a single float value rather than a vector. Typically, the value of this property is not set directly but rather by applying `torque` to the rigidbody. The angular velocity will also decrease automatically under the effect of [angularDamping](Rigidbody2D-angularDamping.md).  
  
Additional resources: [linearVelocity](Rigidbody2D-linearVelocity.md), [AddTorque](Rigidbody2D.AddTorque.md), [AddForceAtPosition](Rigidbody2D.AddForceAtPosition.md) & [angularDamping](Rigidbody2D-angularDamping.md).
