---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.CustomDataModule.GetMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.CustomDataModule.GetMode.html"
source_sha256: 28f815b494d29e2bf7192f2cec0d15ec16ca4d176a8ef962edc7e93ffb6d0e2b
---

# [ParticleSystem.CustomDataModule](ParticleSystem.CustomDataModule.md).GetMode

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public ParticleSystemCustomDataMode GetMode(ParticleSystemCustomData stream);
```

### Parameters

| Parameter | Description |
| --- | --- |
| stream | The name of the custom data stream to query. |

### Returns

**ParticleSystemCustomDataMode**
The type of data being generated for the requested stream.

### Description

Find out the type of custom data that is being generated for the chosen data stream.

Additional resources: [ParticleSystem.CustomDataModule.SetMode](ParticleSystem.CustomDataModule.SetMode.md), [ParticleSystem.GetCustomParticleData](ParticleSystem.GetCustomParticleData.md).
