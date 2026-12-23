---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsShape-bounciness.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsShape-bounciness.html"
source_sha256: cdd28f19a4a9ef87d13081154cb2baefebdc3897e23d58bd86c31453dcc32283
---

# [PhysicsShape](LowLevelPhysics2D.PhysicsShape.md).bounciness

## Declaration

```csharp
public float bounciness;
```

### Description

The bounciness (coefficient of restitution) usually in the range [0, 1].
Values higher than 1 will result in energy being added which can lead to an unstable simulation.
This is assigned to the current [PhysicsShape.surfaceMaterial](LowLevelPhysics2D.PhysicsShape-surfaceMaterial.md).
