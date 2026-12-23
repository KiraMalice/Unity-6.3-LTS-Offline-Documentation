---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.CustomDataModule.GetVector.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.CustomDataModule.GetVector.html"
source_sha256: 8e2a83a9eb8917ffb70522616edca318769fbca2d4fd74a206185a16bc1307e4
---

# [ParticleSystem.CustomDataModule](ParticleSystem.CustomDataModule.md).GetVector

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public ParticleSystem.MinMaxCurve GetVector(ParticleSystemCustomData stream,
int component);
```

### Parameters

| Parameter | Description |
| --- | --- |
| stream | The name of the custom data stream to retrieve the curve from. |
| component | The component index to retrieve the curve for (0-3, mapping to the xyzw components of a Vector4 or float4). |

### Returns

**MinMaxCurve**
The curve being used to generate custom data.

### Description

Get a [MinMaxCurve](ParticleSystem.MinMaxCurve.md), that is being used to generate custom data.

Additional resources: [ParticleSystem.CustomDataModule.SetVector](ParticleSystem.CustomDataModule.SetVector.md), [ParticleSystem.GetCustomParticleData](ParticleSystem.GetCustomParticleData.md).
