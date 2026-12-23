---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsShape.SurfaceMaterial-bouncinessPriority.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsShape.SurfaceMaterial-bouncinessPriority.html"
source_sha256: 237b7f9c4c037ca83d55602c0f10f5caba490a1306a490ed2971ec1a97aa2b32
---

# [PhysicsShape.SurfaceMaterial](LowLevelPhysics2D.PhysicsShape.SurfaceMaterial.md).bouncinessPriority

## Declaration

```csharp
public ushort bouncinessPriority;
```

### Description

The priority for mixing the [PhysicsShape.bounciness](LowLevelPhysics2D.PhysicsShape-bounciness.md) properties when two shapes come into contact.
If the priority of one shape is higher than the other shape then the higher priority [PhysicsShape.SurfaceMaterial.bouncinessMixing](LowLevelPhysics2D.PhysicsShape.SurfaceMaterial-bouncinessMixing.md) will be used.
If the priority of both shapes are the same then simply the higher enumeration value of [MixingMode](LowLevelPhysics2D.PhysicsShape.SurfaceMaterial.MixingMode.md) from both shapes will be used.
