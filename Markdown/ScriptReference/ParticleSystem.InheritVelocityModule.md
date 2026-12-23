---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.InheritVelocityModule.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.InheritVelocityModule.html"
source_sha256: 04518fa07bb696521378381ea5425cc5564ef81b1e59d09b16f579bbc3538055
---

# InheritVelocityModule

struct in
UnityEngine

/

Implemented in:[UnityEngine.ParticleSystemModule](UnityEngine.ParticleSystemModule.md)

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp

```

### Description

The Inherit Velocity Module controls how the velocity of the emitter is transferred to the particles as they are emitted.

NOTE: The inherit velocity module only has an effect if the Particle System is set to simulate in world space. If the system is simulating in local space, this module is ignored.
Additional resources: [ParticleSystem](ParticleSystem.md), [ParticleSystem.inheritVelocity](ParticleSystem-inheritVelocity.md).

### Properties

| Property | Description |
| --- | --- |
| [curve](ParticleSystem.InheritVelocityModule-curve.md) | Curve to define how much of the emitter velocity the system applies during the lifetime of a particle. |
| [curveMultiplier](ParticleSystem.InheritVelocityModule-curveMultiplier.md) | Change the curve multiplier. |
| [enabled](ParticleSystem.InheritVelocityModule-enabled.md) | Specifies whether the InheritVelocityModule is enabled or disabled. |
| [mode](ParticleSystem.InheritVelocityModule-mode.md) | Specifies how to apply emitter velocity to particles. |
