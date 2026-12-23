---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ConstantForce2D-force.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ConstantForce2D-force.html"
source_sha256: f81a5801eeda534f7d761ecf54cae65a7ad3ad1a0a6330d6bde9dd441ff90b16
---

# [ConstantForce2D](ConstantForce2D.md).force

## Declaration

```csharp
public Vector2 force;
```

### Description

The linear force applied to the rigidbody each physics update.

The `force` is specified in the global coordinate frame i.e. independent of the rigid-body rotation and is applied to the center-of-mass therefore no torque is generated.
