---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsBody.ClearForces.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsBody.ClearForces.html"
source_sha256: 253ec5f08b3592b320cba2e5feb637ff4481867e3f6e144eea318b02e34ff472
---

# [PhysicsBody](LowLevelPhysics2D.PhysicsBody.md).ClearForces

## Declaration

```csharp
public void ClearForces();
```

### Description

Clear any user forces that have been applied to this body.
Forces on a body are automatically cleared when a simulation step completes, however under some circumstances it may be desirable to clear the forces explicitly.
