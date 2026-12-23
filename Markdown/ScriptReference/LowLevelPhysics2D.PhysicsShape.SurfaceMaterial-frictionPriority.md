---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsShape.SurfaceMaterial-frictionPriority.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsShape.SurfaceMaterial-frictionPriority.html"
source_sha256: ce4a4a85e2a24dbe0c91ee47bc1f59cc0cbcae325fd2bc00d8adae7bfca089d3
---

# [PhysicsShape.SurfaceMaterial](LowLevelPhysics2D.PhysicsShape.SurfaceMaterial.md).frictionPriority

## Declaration

```csharp
public ushort frictionPriority;
```

### Description

The priority for mixing the [PhysicsShape.friction](LowLevelPhysics2D.PhysicsShape-friction.md) properties when two shapes come into contact.
If the priority of one shape is higher than the other shape then the higher priority [PhysicsShape.SurfaceMaterial.frictionMixing](LowLevelPhysics2D.PhysicsShape.SurfaceMaterial-frictionMixing.md) will be used.
If the priority of both shapes are the same then simply the higher enumeration value of [MixingMode](LowLevelPhysics2D.PhysicsShape.SurfaceMaterial.MixingMode.md) from both shapes will be used.
