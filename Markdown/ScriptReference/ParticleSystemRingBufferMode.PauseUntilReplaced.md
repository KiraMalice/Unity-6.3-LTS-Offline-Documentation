---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystemRingBufferMode.PauseUntilReplaced.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystemRingBufferMode.PauseUntilReplaced.html"
source_sha256: f48444999f3cbe1946834f6cf9c04fc5c27ceab3744b05814dd80bb4f481dc10
---

# [ParticleSystemRingBufferMode](ParticleSystemRingBufferMode.md).PauseUntilReplaced

## Declaration

```csharp

```

### Description

Particle ages pause at the end of their lifetime until they need to be removed. Particles are removed when creating new particles would exceed the Max Particles property.

If they reach the end of the lifetime before being replaced, they remain paused at their final lifetime value. This means that any lifetime based properties, such as curves, use the final value on the curve.
