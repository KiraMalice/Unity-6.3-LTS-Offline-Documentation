---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticlePhysicsExtensions.SetTriggerParticles.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticlePhysicsExtensions.SetTriggerParticles.html"
source_sha256: 1a334c31a3e5c779c0f8eacc86794825b28a7aab6433abdd4441f2baa3ecc7c7
---

# [ParticlePhysicsExtensions](ParticlePhysicsExtensions.md).SetTriggerParticles(ParticleSystem,ParticleSystemTriggerEventType,Particle[],int,int)

## Declaration

```csharp

```

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| ps | Particle system. |
| type | Type of trigger to set particles for. |
| particles | Particle array. |
| offset | Offset into the array, if you only want to write back a subset of the returned particles. |
| count | Number of particles to write, if you only want to write back a subset of the returned particles. |

### Description

Write modified particles back to the Particle System, during a call to OnParticleTrigger.

Additional resources: ParticleSystem.GetTriggerParticles.
