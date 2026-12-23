---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.SubEmittersModule.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.SubEmittersModule.html"
source_sha256: 497f1338147079c5e2e9820ea71d41f2698a30da533cf0673d3f32dac79ff0c4
---

# SubEmittersModule

struct in
UnityEngine

/

Implemented in:[UnityEngine.ParticleSystemModule](UnityEngine.ParticleSystemModule.md)

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp

```

### Description

Script interface for the SubEmittersModule.

The sub-emitters module allows you to spawn particles in child emitters from the positions of particles in the parent system.  
  
This module triggers child particle emission on events such as the birth, death, and collision of particles in the parent system.  
  
Additional resources: [ParticleSystem](ParticleSystem.md), [ParticleSystem.subEmitters](ParticleSystem-subEmitters.md).

### Properties

| Property | Description |
| --- | --- |
| [enabled](ParticleSystem.SubEmittersModule-enabled.md) | Specifies whether the SubEmittersModule is enabled or disabled. |
| [subEmittersCount](ParticleSystem.SubEmittersModule-subEmittersCount.md) | The total number of sub-emitters. |

### Public Methods

| Method | Description |
| --- | --- |
| [AddSubEmitter](ParticleSystem.SubEmittersModule.AddSubEmitter.md) | Add a new sub-emitter. |
| [GetSubEmitterEmitProbability](ParticleSystem.SubEmittersModule.GetSubEmitterEmitProbability.md) | Gets the probability that the sub-emitter emits particles. |
| [GetSubEmitterProperties](ParticleSystem.SubEmittersModule.GetSubEmitterProperties.md) | Gets the properties of the sub-emitter at the given index. |
| [GetSubEmitterSystem](ParticleSystem.SubEmittersModule.GetSubEmitterSystem.md) | Gets the sub-emitter Particle System at the given index. |
| [GetSubEmitterType](ParticleSystem.SubEmittersModule.GetSubEmitterType.md) | Gets the type of the sub-emitter at the given index. |
| [RemoveSubEmitter](ParticleSystem.SubEmittersModule.RemoveSubEmitter.md) | Removes a sub-emitter from the given index in the array. |
| [SetSubEmitterEmitProbability](ParticleSystem.SubEmittersModule.SetSubEmitterEmitProbability.md) | Sets the probability that the sub-emitter emits particles. |
| [SetSubEmitterProperties](ParticleSystem.SubEmittersModule.SetSubEmitterProperties.md) | Sets the properties of the sub-emitter at the given index. |
| [SetSubEmitterSystem](ParticleSystem.SubEmittersModule.SetSubEmitterSystem.md) | Sets the Particle System to use as the sub-emitter at the given index. |
| [SetSubEmitterType](ParticleSystem.SubEmittersModule.SetSubEmitterType.md) | Sets the type of the sub-emitter at the given index. |
