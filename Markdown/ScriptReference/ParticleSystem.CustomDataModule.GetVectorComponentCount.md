---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.CustomDataModule.GetVectorComponentCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.CustomDataModule.GetVectorComponentCount.html"
source_sha256: d59ec76cde8a22c7ceccbe2111acd50b90c0da59f8faab02f59339fcd1bc6628
---

# [ParticleSystem.CustomDataModule](ParticleSystem.CustomDataModule.md).GetVectorComponentCount

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public int GetVectorComponentCount(ParticleSystemCustomData stream);
```

### Parameters

| Parameter | Description |
| --- | --- |
| stream | The name of the custom data stream to retrieve the curve from. |

### Returns

**int**
The number of curves.

### Description

Query how many [MinMaxCurve](ParticleSystem.MinMaxCurve.md) elements are being used to generate this stream of custom data.

Additional resources: [ParticleSystem.CustomDataModule.SetVectorComponentCount](ParticleSystem.CustomDataModule.SetVectorComponentCount.md), [ParticleSystem.GetCustomParticleData](ParticleSystem.GetCustomParticleData.md).
