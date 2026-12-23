---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystemCullingMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystemCullingMode.html"
source_sha256: e6002ac90430ac7c7f33d6861406f2a5fcc53be95f6e63d5c8cb079d36cfbc27
---

# ParticleSystemCullingMode

enumeration

## Declaration

```csharp

```

### Description

The action to perform when the Particle System is offscreen.

### Properties

| Property | Description |
| --- | --- |
| [Automatic](ParticleSystemCullingMode.Automatic.md) | For looping effects, the simulation is paused when offscreen, and for one-shot effects, the simulation will continue playing. |
| [PauseAndCatchup](ParticleSystemCullingMode.PauseAndCatchup.md) | Pause the Particle System simulation when it is offscreen, and perform an extra simulation when the system comes back onscreen, creating the impression that it was never paused. Use ParticleSystemCullingMode.AlwaysSimulate instead if the particle system moves, especially if the \*\*Simulation Space\*\* is set to \*\*World\*\*. Otherwise the bounds Unity uses for culling might not be accurate. |
| [Pause](ParticleSystemCullingMode.Pause.md) | Pause the Particle System simulation when it is offscreen. |
| [AlwaysSimulate](ParticleSystemCullingMode.AlwaysSimulate.md) | Continue simulating the Particle System when it is offscreen. |
