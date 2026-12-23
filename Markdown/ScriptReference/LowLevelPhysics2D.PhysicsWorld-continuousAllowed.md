---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsWorld-continuousAllowed.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsWorld-continuousAllowed.html"
source_sha256: ec2dc724b42637e69ff78925d616fcd2a8dbb5d6a5fb40850c74a7b04b348fe0
---

# [PhysicsWorld](LowLevelPhysics2D.PhysicsWorld.md).continuousAllowed

## Declaration

```csharp
public bool continuousAllowed;
```

### Description

Controls if continuous collision detection will be used between Dynamic and Static bodies.
Generally you should keep continuous collision enabled to prevent fast moving objects from going through Static objects.
The performance gain from disabling continuous collision is minor.
