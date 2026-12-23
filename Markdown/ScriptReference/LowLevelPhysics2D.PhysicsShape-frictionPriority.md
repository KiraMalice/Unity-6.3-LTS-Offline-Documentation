---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsShape-frictionPriority.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsShape-frictionPriority.html"
source_sha256: a377184028f0a4004a580791b587843093a1956e167143d3fc3dc44cbf613ef5
---

# [PhysicsShape](LowLevelPhysics2D.PhysicsShape.md).frictionPriority

## Declaration

```csharp
public ushort frictionPriority;
```

### Description

The priority for combining the [PhysicsShape.friction](LowLevelPhysics2D.PhysicsShape-friction.md) properties when two shapes come into contact.
If the priority of one shape is higher than the other shape then the higher priority [PhysicsShape.SurfaceMaterial.frictionMixing](LowLevelPhysics2D.PhysicsShape.SurfaceMaterial-frictionMixing.md) will be used.
If the priority of both shapes are the same then simply the higher enumeration value of UnityEngine.PhysicsMaterialCombine2D from both shapes will be used.
This is assigned to the current [PhysicsShape.surfaceMaterial](LowLevelPhysics2D.PhysicsShape-surfaceMaterial.md).
