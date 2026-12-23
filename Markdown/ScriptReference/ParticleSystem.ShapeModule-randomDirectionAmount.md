---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.ShapeModule-randomDirectionAmount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.ShapeModule-randomDirectionAmount.html"
source_sha256: 6e5a437d54b5aaba1bee7ce923ea5b496b8b3f845a6ba58fffab3d34a5884229
---

# [ParticleSystem.ShapeModule](ParticleSystem.ShapeModule.md).randomDirectionAmount

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public float randomDirectionAmount;
```

### Description

Randomizes the starting direction of particles.

This accepts values from 0 to 1, where 0 causes the particles to retain their default direction and 1 causes a completely random direction. Values in between 0 and 1 blend the default shape direction with a random direction. This means that at 0.5, you get 50% of the default shape and 50% of a randomized direction.
Additional resources: [ParticleSystem.ShapeModule.shapeType](ParticleSystem.ShapeModule-shapeType.md).
