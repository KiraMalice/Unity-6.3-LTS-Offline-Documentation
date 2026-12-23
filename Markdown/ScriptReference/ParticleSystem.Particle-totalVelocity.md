---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.Particle-totalVelocity.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.Particle-totalVelocity.html"
source_sha256: d05f49253b6d1ed429422a10701633255c0a4e0db5192417ab64d6dde9f5262d
---

# [ParticleSystem.Particle](ParticleSystem.Particle.md).totalVelocity

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public Vector3 totalVelocity;
```

### Description

The total velocity of the particle.

This is calculated as the sum of [ParticleSystem.Particle.velocity](ParticleSystem.Particle-velocity.md) and [ParticleSystem.Particle.animatedVelocity](ParticleSystem.Particle-animatedVelocity.md). Some particle features use the physics-based velocity, and other features use the animated velocity. Use this property to obtain the total combined velocity of the particle.
