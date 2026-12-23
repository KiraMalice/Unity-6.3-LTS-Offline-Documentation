---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/FrictionJoint2D-maxTorque.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/FrictionJoint2D-maxTorque.html"
source_sha256: 0edcfd616cce1886e99e9ea44569c6882cf1e6f6d11911e18798170c3966f81c
---

# [FrictionJoint2D](FrictionJoint2D.md).maxTorque

## Declaration

```csharp
public float maxTorque;
```

### Description

The maximum torque that can be generated when trying to maintain the friction joint constraint.

The joint constantly tries to reduce the ::Rigidbody2D::angularVelocity using the maximum torque. Because you can use very high torque limit, you can essentially reduce an objects rotation to almost zero.  
  
Additional resources: [maxForce](FrictionJoint2D-maxForce.md), ::Rigidbody2D::angularVelocity.
