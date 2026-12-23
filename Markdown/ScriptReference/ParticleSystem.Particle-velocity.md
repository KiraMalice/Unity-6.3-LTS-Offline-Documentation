---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.Particle-velocity.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.Particle-velocity.html"
source_sha256: ffa90b1935a5c9327faf751edb1ec55ac8d809244c639b0d47161953e82e10ab
---

# [ParticleSystem.Particle](ParticleSystem.Particle.md).velocity

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public Vector3 velocity;
```

### Description

The velocity of the particle, measured in units per second.

This velocity is used for effects that are based on physics. Examples of features that use this type of velocity are the Force module, Gravity, and Start Speed. The system stores this velocity across frames, and reapplies it to the particle position on each simulation step.  
  
The velocity is also used by the [ParticleSystemRenderer](ParticleSystemRenderer.md) if *Render Mode* is
set to [ParticleSystemRenderMode.Stretch](ParticleSystemRenderMode.Stretch.md).  
  
Additional resources: [ParticleSystem.Particle.animatedVelocity](ParticleSystem.Particle-animatedVelocity.md), [ParticleSystem.Particle.totalVelocity](ParticleSystem.Particle-totalVelocity.md).
