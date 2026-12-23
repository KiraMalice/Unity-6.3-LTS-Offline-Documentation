---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.CustomDataModule.GetColor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.CustomDataModule.GetColor.html"
source_sha256: 760044d6214d4909c4a29b7d0255063398b3ac9f24318eebcc567838c0b94a01
---

# [ParticleSystem.CustomDataModule](ParticleSystem.CustomDataModule.md).GetColor

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public ParticleSystem.MinMaxGradient GetColor(ParticleSystemCustomData stream);
```

### Parameters

| Parameter | Description |
| --- | --- |
| stream | The name of the custom data stream to retrieve the gradient from. |

### Returns

**MinMaxGradient**
The color gradient being used to generate custom color data.

### Description

Get a [MinMaxGradient](ParticleSystem.MinMaxGradient.md), that is being used to generate custom HDR color data.

Additional resources: [ParticleSystem.CustomDataModule.SetColor](ParticleSystem.CustomDataModule.SetColor.md), [ParticleSystem.GetCustomParticleData](ParticleSystem.GetCustomParticleData.md).
