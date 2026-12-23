---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticlePhysicsExtensions.GetTriggerParticles.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticlePhysicsExtensions.GetTriggerParticles.html"
source_sha256: 4006d1d95a8644fbc783e89276289a24ffc453a4d5581622ef9019680613a88d
---

# [ParticlePhysicsExtensions](ParticlePhysicsExtensions.md).GetTriggerParticles(ParticleSystem,ParticleSystemTriggerEventType,Particle[])

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| ps | Particle system. |
| type | Type of trigger to return particles for. |
| particles | The array of particles matching the trigger event type. |

### Returns

**void**
Number of particles with this trigger event type.

### Description

Get the particles that met the condition in the particle trigger module. Returns the number of particles written to the array.

This method is typically called from [MonoBehaviour.OnParticleTrigger](MonoBehaviour.OnParticleTrigger.md) in response to a trigger callback.
