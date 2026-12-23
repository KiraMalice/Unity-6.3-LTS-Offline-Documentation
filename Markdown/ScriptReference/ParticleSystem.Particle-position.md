---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.Particle-position.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.Particle-position.html"
source_sha256: e5e70990514f470a4e7b9898fb6bb4ad340e384d076bf608b93ab03147cab175
---

# [ParticleSystem.Particle](ParticleSystem.Particle.md).position

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public Vector3 position;
```

### Description

The position of the particle.

The position is defined relative to the simulation space (ie, world space or local space) set by the simulationSpace property. You can use [Transform.TransformPoint](Transform.TransformPoint.md) and [Transform.InverseTransformPoint](Transform.InverseTransformPoint.md) to convert points between local and world space as necessary.
