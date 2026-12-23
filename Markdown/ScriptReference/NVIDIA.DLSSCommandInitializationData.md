---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/NVIDIA.DLSSCommandInitializationData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/NVIDIA.DLSSCommandInitializationData.html"
source_sha256: 9558ae2296c7740edc078d8b6cf0181ca368ecba80db67415fc2f4bbd9efcd08
---

# DLSSCommandInitializationData

struct in
UnityEngine.NVIDIA

/

Implemented in:[UnityEngine.NVIDIAModule](UnityEngine.NVIDIAModule.md)

## Declaration

```csharp

```

### Description

Represent the initialization state of a [DLSSContext](NVIDIA.DLSSContext.md). You can only use and set this when calling [GraphicsDevice.CreateFeature](NVIDIA.GraphicsDevice.CreateFeature.md).

### Properties

| Property | Description |
| --- | --- |
| [featureFlags](NVIDIA.DLSSCommandInitializationData-featureFlags.md) | Bit mask containing feature flags to be used for DLSS. |
| [inputRTHeight](NVIDIA.DLSSCommandInitializationData-inputRTHeight.md) | The texture input height size of the input buffers in texels. |
| [inputRTWidth](NVIDIA.DLSSCommandInitializationData-inputRTWidth.md) | The texture input width size of the input buffers in texels. |
| [outputRTHeight](NVIDIA.DLSSCommandInitializationData-outputRTHeight.md) | The output buffer height size in texels to upscale to. |
| [outputRTWidth](NVIDIA.DLSSCommandInitializationData-outputRTWidth.md) | The output buffer width size in texels to upscale to. |
| [presetBalancedMode](NVIDIA.DLSSCommandInitializationData-presetBalancedMode.md) | DLSS Render Preset for Balanced mode. |
| [presetDlaaMode](NVIDIA.DLSSCommandInitializationData-presetDlaaMode.md) | DLSS Render Preset for DLAA mode. |
| [presetPerformanceMode](NVIDIA.DLSSCommandInitializationData-presetPerformanceMode.md) | DLSS Render Preset for Performance mode. |
| [presetQualityMode](NVIDIA.DLSSCommandInitializationData-presetQualityMode.md) | DLSS Render Preset for Quality mode. |
| [presetUltraPerformanceMode](NVIDIA.DLSSCommandInitializationData-presetUltraPerformanceMode.md) | DLSS Render Preset for Ultra Performance mode. |
| [quality](NVIDIA.DLSSCommandInitializationData-quality.md) | The quality mode for DLSS. |

### Public Methods

| Method | Description |
| --- | --- |
| [GetFlag](NVIDIA.DLSSCommandInitializationData.GetFlag.md) | Helper function. Gets weither if a DLSS feature is set or unset. Additional resources: DLSSFeatureFlags. |
| [SetFlag](NVIDIA.DLSSCommandInitializationData.SetFlag.md) | Helper function. Controls the feature flags used by DLSS. Additional resources: DLSSFeatureFlags. |
