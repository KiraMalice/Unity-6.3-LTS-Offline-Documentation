---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsBodyDefinition-angularDamping.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsBodyDefinition-angularDamping.html"
source_sha256: 696b4692af512ed386a38196b663a13e645a6021493f04c5650a3a730cecdcd2
---

# [PhysicsBodyDefinition](LowLevelPhysics2D.PhysicsBodyDefinition.md).angularDamping

## Declaration

```csharp
public float angularDamping;
```

### Description

Angular damping is used to reduce the angular velocity over time i.e. slow down rotating bodies.
The damping parameter can be larger than 1.0f but the damping effect becomes sensitive to the time step when the damping parameter is large.
