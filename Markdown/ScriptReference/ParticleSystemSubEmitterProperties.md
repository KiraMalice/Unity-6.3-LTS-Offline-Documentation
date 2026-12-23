---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystemSubEmitterProperties.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystemSubEmitterProperties.html"
source_sha256: ade495f85f1452ca369466e6746966825c4605a9a98740c89bcee0074fb65ade
---

# ParticleSystemSubEmitterProperties

enumeration

## Declaration

```csharp

```

### Description

The properties of sub-emitter particles.

### Properties

| Property | Description |
| --- | --- |
| [InheritNothing](ParticleSystemSubEmitterProperties.InheritNothing.md) | When spawning new particles, do not inherit any properties from the parent particles. |
| [InheritEverything](ParticleSystemSubEmitterProperties.InheritEverything.md) | When spawning new particles, inherit all available properties from the parent particles. |
| [InheritColor](ParticleSystemSubEmitterProperties.InheritColor.md) | When spawning new particles, multiply the start color by the color of the parent particles. |
| [InheritSize](ParticleSystemSubEmitterProperties.InheritSize.md) | When spawning new particles, multiply the start size by the size of the parent particles. |
| [InheritRotation](ParticleSystemSubEmitterProperties.InheritRotation.md) | When spawning new particles, add the start rotation to the rotation of the parent particles. |
| [InheritLifetime](ParticleSystemSubEmitterProperties.InheritLifetime.md) | New particles will have a shorter lifespan, the closer their parent particles are to death. |
| [InheritDuration](ParticleSystemSubEmitterProperties.InheritDuration.md) | When spawning new particles, use the duration and age properties from the parent system, when sampling MainModule curves in the Sub-Emitter. |
