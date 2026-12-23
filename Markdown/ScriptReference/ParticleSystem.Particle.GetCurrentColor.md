---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.Particle.GetCurrentColor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.Particle.GetCurrentColor.html"
source_sha256: 565f2f36a294c38a67c3d020270c0397781f4c1b17ac7bba8f58b6580b6b9ee3
---

# [ParticleSystem.Particle](ParticleSystem.Particle.md).GetCurrentColor

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public Color32 GetCurrentColor(ParticleSystem system);
```

### Parameters

| Parameter | Description |
| --- | --- |
| system | The Particle System from which this particle was emitted. |

### Returns

**Color32**
Current color.

### Description

Calculate the current color of the particle by applying the relevant curves to its startColor property.
