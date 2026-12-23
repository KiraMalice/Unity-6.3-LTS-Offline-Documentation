---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/FrictionJoint2D-maxForce.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/FrictionJoint2D-maxForce.html"
source_sha256: 4e88ae185c9952e9ec52ef9fa6d3b741576ade010d9b93e175714b76627dd6f9
---

# [FrictionJoint2D](FrictionJoint2D.md).maxForce

## Declaration

```csharp
public float maxForce;
```

### Description

The maximum force that can be generated when trying to maintain the friction joint constraint.

The joint constantly tries to reduce the ::Rigidbody2D::velocity using the maximum force. Because you can use very high force limit, you can essential reduce an objects movement to almost zero.  
  
Additional resources: [maxTorque](FrictionJoint2D-maxTorque.md), ::Rigidbody2D::velocity.
