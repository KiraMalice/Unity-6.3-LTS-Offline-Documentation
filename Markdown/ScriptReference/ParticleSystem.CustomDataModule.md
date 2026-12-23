---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.CustomDataModule.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.CustomDataModule.html"
source_sha256: e48858e31bbb764b6ecb838ab5a6f72d6fdfc78b2bb8e25c8e325b4c8186fd90
---

# CustomDataModule

struct in
UnityEngine

/

Implemented in:[UnityEngine.ParticleSystemModule](UnityEngine.ParticleSystemModule.md)

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp

```

### Description

Script interface for the CustomDataModule of a Particle System.

Additional resources: [ParticleSystem](ParticleSystem.md), [ParticleSystem.customData](ParticleSystem-customData.md).

### Properties

| Property | Description |
| --- | --- |
| [enabled](ParticleSystem.CustomDataModule-enabled.md) | Specifies whether the CustomDataModule is enabled or disabled. |

### Public Methods

| Method | Description |
| --- | --- |
| [GetColor](ParticleSystem.CustomDataModule.GetColor.md) | Get a MinMaxGradient, that is being used to generate custom HDR color data. |
| [GetMode](ParticleSystem.CustomDataModule.GetMode.md) | Find out the type of custom data that is being generated for the chosen data stream. |
| [GetVector](ParticleSystem.CustomDataModule.GetVector.md) | Get a MinMaxCurve, that is being used to generate custom data. |
| [GetVectorComponentCount](ParticleSystem.CustomDataModule.GetVectorComponentCount.md) | Query how many MinMaxCurve elements are being used to generate this stream of custom data. |
| [SetColor](ParticleSystem.CustomDataModule.SetColor.md) | Set a MinMaxGradient, in order to generate custom HDR color data. |
| [SetMode](ParticleSystem.CustomDataModule.SetMode.md) | Choose the type of custom data to generate for the chosen data stream. |
| [SetVector](ParticleSystem.CustomDataModule.SetVector.md) | Set a MinMaxCurve, in order to generate custom data. |
| [SetVectorComponentCount](ParticleSystem.CustomDataModule.SetVectorComponentCount.md) | Specify how many curves are used to generate custom data for this stream. |
