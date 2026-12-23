---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystemRingBufferMode.LoopUntilReplaced.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystemRingBufferMode.LoopUntilReplaced.html"
source_sha256: b3543c18e3cc0c2871a3754b578cd6002b28f92fb5e55645155d5984ef59f95b
---

# [ParticleSystemRingBufferMode](ParticleSystemRingBufferMode.md).LoopUntilReplaced

## Declaration

```csharp

```

### Description

Particle ages loop until they need to be removed. Particles are removed when creating new particles would exceed the Max Particles property.

When using this mode, particle ages will loop in the range specified by [ParticleSystem.MainModule.ringBufferLoopRange](ParticleSystem.MainModule-ringBufferLoopRange.md). When they need to be removed, they stop looping, but continue to play until their age reaches their lifetime value. This looping behaviour means that any lifetime based properties, such as curves, repeat the portion of the curve specified by the loop range.
