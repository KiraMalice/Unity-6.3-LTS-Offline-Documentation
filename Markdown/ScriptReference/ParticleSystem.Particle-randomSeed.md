---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.Particle-randomSeed.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.Particle-randomSeed.html"
source_sha256: 7cd733015f9073990cb8bdd2b7e61f4041dd6299110c688cdc86739822299d33
---

# [ParticleSystem.Particle](ParticleSystem.Particle.md).randomSeed

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public uint randomSeed;
```

### Description

The random seed of the particle.

Each particle has its own seed, in order to produce deterministic results during simulation. For example, if a particle uses a random color selected from a gradient, the seed ensures that the same color is generated on each frame.  
  
You may also use this seed when generating per-particle random numbers, by passing it to [Random.InitState](Random.InitState.md).
