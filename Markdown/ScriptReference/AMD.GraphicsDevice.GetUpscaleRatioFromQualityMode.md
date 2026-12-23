---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AMD.GraphicsDevice.GetUpscaleRatioFromQualityMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AMD.GraphicsDevice.GetUpscaleRatioFromQualityMode.html"
source_sha256: 2d6ea1a08981bb61a5bbc6ece772b2ebc6fa7f843b7611446a6647b2a07e0d6a
---

# [GraphicsDevice](AMD.GraphicsDevice.md).GetUpscaleRatioFromQualityMode

## Declaration

```csharp
public float GetUpscaleRatioFromQualityMode(AMD.FSR2Quality qualityMode);
```

### Parameters

| Parameter | Description |
| --- | --- |
| qualityMode | The input quality mode. See [FSR2Quality](AMD.FSR2Quality.md) for the list of quality modes. |

### Returns

**float**
The upscaling per-dimension ratio.

### Description

Gets a precomputed upscaling ratio based on a preset quality setting.
