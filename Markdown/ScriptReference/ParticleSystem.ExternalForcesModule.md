---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.ExternalForcesModule.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.ExternalForcesModule.html"
source_sha256: 1bf1098d3bcadf19c1ad5adde169b14cf83cbc5a647ea52b41e39eeeecc06174
---

# ExternalForcesModule

struct in
UnityEngine

/

Implemented in:[UnityEngine.ParticleSystemModule](UnityEngine.ParticleSystemModule.md)

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp

```

### Description

Script interface for the ExternalForcesModule of a Particle System.

Additional resources: [ParticleSystem](ParticleSystem.md), [ParticleSystem.externalForces](ParticleSystem-externalForces.md).

### Properties

| Property | Description |
| --- | --- |
| [enabled](ParticleSystem.ExternalForcesModule-enabled.md) | Specifies whether the ExternalForcesModule is enabled or disabled. |
| [influenceCount](ParticleSystem.ExternalForcesModule-influenceCount.md) | The number of Force Fields explicitly provided to the influencers list. |
| [influenceFilter](ParticleSystem.ExternalForcesModule-influenceFilter.md) | Apply all Force Fields belonging to a matching Layer to this Particle System. |
| [influenceMask](ParticleSystem.ExternalForcesModule-influenceMask.md) | Particle System Force Field Components with a matching Layer affect this Particle System. |
| [multiplier](ParticleSystem.ExternalForcesModule-multiplier.md) | Multiplies the magnitude of external forces affecting the particles. |
| [multiplierCurve](ParticleSystem.ExternalForcesModule-multiplierCurve.md) | Multiplies the magnitude of applied external forces. |

### Public Methods

| Method | Description |
| --- | --- |
| [AddInfluence](ParticleSystem.ExternalForcesModule.AddInfluence.md) | Adds a ParticleSystemForceField to the influencers list. |
| [GetInfluence](ParticleSystem.ExternalForcesModule.GetInfluence.md) | Gets the ParticleSystemForceField at the given index in the influencers list. |
| [IsAffectedBy](ParticleSystem.ExternalForcesModule.IsAffectedBy.md) | Determines whether any particles are inside the influence of a Force Field. |
| [RemoveAllInfluences](ParticleSystem.ExternalForcesModule.RemoveAllInfluences.md) | Removes every Force Field from the influencers list. |
| [RemoveInfluence](ParticleSystem.ExternalForcesModule.RemoveInfluence.md) | Removes the Force Field from the influencers list at the given index. |
| [SetInfluence](ParticleSystem.ExternalForcesModule.SetInfluence.md) | Assigns the Force Field at the given index in the influencers list. |
