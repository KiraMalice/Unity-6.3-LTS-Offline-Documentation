---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystemCullingMode.PauseAndCatchup.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystemCullingMode.PauseAndCatchup.html"
source_sha256: 0fc312268d4a97796df6e81dfefb943283cbd0248b091a653ae427fa97fb3f49
---

# [ParticleSystemCullingMode](ParticleSystemCullingMode.md).PauseAndCatchup

## Declaration

```csharp

```

### Description

Pause the Particle System simulation when it is offscreen, and perform an extra simulation when the system comes back onscreen, creating the impression that it was never paused.
Use [ParticleSystemCullingMode.AlwaysSimulate](ParticleSystemCullingMode.AlwaysSimulate.md) instead if the particle system moves, especially if the \*\*Simulation Space\*\* is set to \*\*World\*\*. Otherwise the bounds Unity uses for culling might not be accurate.
