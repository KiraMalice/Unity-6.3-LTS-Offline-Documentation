---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.Particle-animatedVelocity.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.Particle-animatedVelocity.html"
source_sha256: 6599dec28b366c46d8b5530a046a9f0a4f530e0c75e154e6fd42e2af00775bc2
---

# [ParticleSystem.Particle](ParticleSystem.Particle.md).animatedVelocity

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public Vector3 animatedVelocity;
```

### Description

The animated velocity of the particle.

You can use animated velocity for effects that are not based on physics, but are instead based on creating a specific velocity over time. Modules such as Noise and VelocityOverLifetime use this type of velocity. This module does not store this velocity across frames, because modules that use this value calculate a new velocity value each frame.  
  
[ParticleSystemRenderer](ParticleSystemRenderer.md) also uses animated velocity if *Render Mode* is
set to [ParticleSystemRenderMode.Stretch](ParticleSystemRenderMode.Stretch.md).  
  
Additional resources: [ParticleSystem.Particle.velocity](ParticleSystem.Particle-velocity.md), [ParticleSystem.Particle.totalVelocity](ParticleSystem.Particle-totalVelocity.md).
