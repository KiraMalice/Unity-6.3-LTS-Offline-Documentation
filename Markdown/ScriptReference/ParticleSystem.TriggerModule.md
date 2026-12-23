---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.TriggerModule.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.TriggerModule.html"
source_sha256: 8c0e116d6e83921ddfacb69b600539a77309d2d387c148b84ea1a88b09e974ac
---

# TriggerModule

struct in
UnityEngine

/

Implemented in:[UnityEngine.ParticleSystemModule](UnityEngine.ParticleSystemModule.md)

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp

```

### Description

Script interface for the TriggerModule.

This module is useful for killing particles when they touch a set of collision shapes, or for calling a script command to let you apply custom particle behaviors when the trigger is activated.  
  
The example code for [MonoBehaviour.OnParticleTrigger](MonoBehaviour.OnParticleTrigger.md) shows how the callback type action works.  
  
Additional resources: [ParticleSystem](ParticleSystem.md), [ParticleSystem.trigger](ParticleSystem-trigger.md).

### Properties

| Property | Description |
| --- | --- |
| [colliderCount](ParticleSystem.TriggerModule-colliderCount.md) | Indicates the number of collision shapes attached to this Particle System trigger. |
| [colliderQueryMode](ParticleSystem.TriggerModule-colliderQueryMode.md) | Determines whether collider information is available when calling [[ParticleSystem::GetTriggerParticles]]. |
| [enabled](ParticleSystem.TriggerModule-enabled.md) | Specifies whether the TriggerModule is enabled or disabled. |
| [enter](ParticleSystem.TriggerModule-enter.md) | Choose what action to perform when particles enter the trigger volume. |
| [exit](ParticleSystem.TriggerModule-exit.md) | Choose what action to perform when particles leave the trigger volume. |
| [inside](ParticleSystem.TriggerModule-inside.md) | Choose what action to perform when particles are inside the trigger volume. |
| [outside](ParticleSystem.TriggerModule-outside.md) | Choose what action to perform when particles are outside the trigger volume. |
| [radiusScale](ParticleSystem.TriggerModule-radiusScale.md) | A multiplier Unity applies to the size of each particle before it processes overlaps. |

### Public Methods

| Method | Description |
| --- | --- |
| [AddCollider](ParticleSystem.TriggerModule.AddCollider.md) | Adds a Collision shape associated with this Particle System trigger. |
| [GetCollider](ParticleSystem.TriggerModule.GetCollider.md) | Gets a collision shape associated with this Particle System trigger. |
| [RemoveCollider](ParticleSystem.TriggerModule.RemoveCollider.md) | Removes a collision shape associated with this Particle System trigger. |
| [SetCollider](ParticleSystem.TriggerModule.SetCollider.md) | Sets a Collision shape associated with this Particle System trigger. |
