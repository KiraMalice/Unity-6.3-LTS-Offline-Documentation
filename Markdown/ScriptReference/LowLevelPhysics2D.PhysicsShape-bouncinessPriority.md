---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsShape-bouncinessPriority.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsShape-bouncinessPriority.html"
source_sha256: 8f54619f6362796962a790cbde02fecd600667619bd3875695ae65a3ba9ee698
---

# [PhysicsShape](LowLevelPhysics2D.PhysicsShape.md).bouncinessPriority

## Declaration

```csharp
public ushort bouncinessPriority;
```

### Description

The priority for combining the [PhysicsShape.bounciness](LowLevelPhysics2D.PhysicsShape-bounciness.md) properties when two shapes come into contact.
If the priority of one shape is higher than the other shape then the higher priority [PhysicsShape.SurfaceMaterial.bouncinessMixing](LowLevelPhysics2D.PhysicsShape.SurfaceMaterial-bouncinessMixing.md) will be used.
If the priority of both shapes are the same then simply the higher enumeration value of UnityEngine.PhysicsMaterialCombine2D from both shapes will be used.
This is assigned to the current [PhysicsShape.surfaceMaterial](LowLevelPhysics2D.PhysicsShape-surfaceMaterial.md).
