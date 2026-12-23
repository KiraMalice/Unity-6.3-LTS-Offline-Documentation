---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.LifetimeByEmitterSpeedModule.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.LifetimeByEmitterSpeedModule.html"
source_sha256: cd4919c81938a15cdcd383f6cd31ab6ce3401ee6a2e6ea9471afa77e76f24549
---

# LifetimeByEmitterSpeedModule

struct in
UnityEngine

/

Implemented in:[UnityEngine.ParticleSystemModule](UnityEngine.ParticleSystemModule.md)

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp

```

### Description

The Lifetime By Emitter Speed Module controls the initial lifetime of each particle based on the speed of the emitter when the particle was spawned.

This module multiplies the start lifetime of particles with a value that depends on the speed of the object that spawned them. For most Particle Systems, this is the GameObject velocity, but for sub-emitters, the velocity comes from the parent particle that the sub-emitter particle originated from.  
  
Additional resources: [ParticleSystem](ParticleSystem.md), [ParticleSystem.MainModule.startLifetime](ParticleSystem.MainModule-startLifetime.md).

### Properties

| Property | Description |
| --- | --- |
| [curve](ParticleSystem.LifetimeByEmitterSpeedModule-curve.md) | Use this curve to define which value to multiply the start lifetime of a particle with, based on the speed of the emitter when the particle is spawned. |
| [curveMultiplier](ParticleSystem.LifetimeByEmitterSpeedModule-curveMultiplier.md) | Use this property to change the curve multiplier. |
| [enabled](ParticleSystem.LifetimeByEmitterSpeedModule-enabled.md) | Use this property to enable or disable the LifetimeByEmitterSpeed module. |
| [range](ParticleSystem.LifetimeByEmitterSpeedModule-range.md) | Control the start lifetime multiplier between these minimum and maximum speeds of the emitter. |
