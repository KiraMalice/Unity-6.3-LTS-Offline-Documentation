---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.Particle-remainingLifetime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.Particle-remainingLifetime.html"
source_sha256: 0eb30c6afce953065a964b46688b704db0adad8f6b2d515c5d31aa695fe5bb6d
---

# [ParticleSystem.Particle](ParticleSystem.Particle.md).remainingLifetime

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public float remainingLifetime;
```

### Description

The remaining lifetime of the particle.

This is the time, in seconds, for how long this particle remains alive.
When the lifetime drops below zero, the system destroys the particle.
