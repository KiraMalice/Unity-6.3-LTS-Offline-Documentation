---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystemRingBufferMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystemRingBufferMode.html"
source_sha256: a3473fb5a64b5f040961a660065fa015e5c0937a2955d2488fd6a25f1c6e27ab
---

# ParticleSystemRingBufferMode

enumeration

## Declaration

```csharp

```

### Description

Control how particles are removed from the Particle System.

### Properties

| Property | Description |
| --- | --- |
| [Disabled](ParticleSystemRingBufferMode.Disabled.md) | Particles are removed when their age exceeds their lifetime. |
| [PauseUntilReplaced](ParticleSystemRingBufferMode.PauseUntilReplaced.md) | Particle ages pause at the end of their lifetime until they need to be removed. Particles are removed when creating new particles would exceed the Max Particles property. |
| [LoopUntilReplaced](ParticleSystemRingBufferMode.LoopUntilReplaced.md) | Particle ages loop until they need to be removed. Particles are removed when creating new particles would exceed the Max Particles property. |
