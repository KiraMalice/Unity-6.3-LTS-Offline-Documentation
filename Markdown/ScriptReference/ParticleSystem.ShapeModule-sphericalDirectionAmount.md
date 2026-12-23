---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.ShapeModule-sphericalDirectionAmount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.ShapeModule-sphericalDirectionAmount.html"
source_sha256: 087c92ef7c622ec98c78d79e1cc5fcfd2a5d164b44936d80290dac16f092dfd1
---

# [ParticleSystem.ShapeModule](ParticleSystem.ShapeModule.md).sphericalDirectionAmount

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public float sphericalDirectionAmount;
```

### Description

Makes particles move in a spherical direction from their starting point.

This accepts values from 0 to 1, where 0 causes the particles to retain their default direction and 1 causes a completely spherical direction. Values in between 0 and 1 blend the default shape direction with a spherical direction. This means that at 0.5, you get 50% of the default shape and 50% of a spherical direction. At 1, the particle direction points outwards from the center to create a uniform sphere.
Additional resources: [ParticleSystem.ShapeModule.shapeType](ParticleSystem.ShapeModule-shapeType.md).
