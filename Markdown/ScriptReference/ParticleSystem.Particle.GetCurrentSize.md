---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.Particle.GetCurrentSize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.Particle.GetCurrentSize.html"
source_sha256: a712b4e4deb649e70703adb7971744a406fe39a93cbbf4e60a8c273e3711d9ed
---

# [ParticleSystem.Particle](ParticleSystem.Particle.md).GetCurrentSize

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public float GetCurrentSize(ParticleSystem system);
```

### Parameters

| Parameter | Description |
| --- | --- |
| system | The Particle System from which this particle was emitted. |

### Returns

**float**
Current size.

### Description

Calculate the current size of the particle by applying the relevant curves to its startSize property.
