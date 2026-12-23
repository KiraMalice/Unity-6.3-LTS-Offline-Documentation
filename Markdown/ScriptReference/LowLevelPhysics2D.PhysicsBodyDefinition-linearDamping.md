---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsBodyDefinition-linearDamping.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsBodyDefinition-linearDamping.html"
source_sha256: 40ff773d6a5db96c90f4043056b93f946aae93077f7b83b5ed82cc0fa3d142d9
---

# [PhysicsBodyDefinition](LowLevelPhysics2D.PhysicsBodyDefinition.md).linearDamping

## Declaration

```csharp
public float linearDamping;
```

### Description

Linear damping is use to reduce the linear velocity i.e. slow down translating bodies.
The damping parameter can be larger than 1 but the damping effect becomes sensitive to the time step when the damping parameter is large.
Generally linear damping is undesirable because it makes objects move slowly as if they are floating.
