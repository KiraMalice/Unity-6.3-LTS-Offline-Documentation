---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.Particle.GetCurrentSize3D.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.Particle.GetCurrentSize3D.html"
source_sha256: ef9ab4c24c203b4e244d8aa53e2ba49ac3b0c1274655f5889d4d560ce404fdc4
---

# [ParticleSystem.Particle](ParticleSystem.Particle.md).GetCurrentSize3D

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public Vector3 GetCurrentSize3D(ParticleSystem system);
```

### Parameters

| Parameter | Description |
| --- | --- |
| system | The Particle System from which this particle was emitted. |

### Returns

**Vector3**
Current size.

### Description

Calculate the current 3D size of the particle by applying the relevant curves to its startSize3D property.
