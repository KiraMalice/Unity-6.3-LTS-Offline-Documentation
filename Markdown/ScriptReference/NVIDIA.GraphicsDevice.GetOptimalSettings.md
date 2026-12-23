---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/NVIDIA.GraphicsDevice.GetOptimalSettings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/NVIDIA.GraphicsDevice.GetOptimalSettings.html"
source_sha256: b25e7541c654cc65c4badca0ad4aa774074816d7dbc93f03d2f8ee0af313f2e0
---

# [GraphicsDevice](NVIDIA.GraphicsDevice.md).GetOptimalSettings

## Declaration

```csharp
public bool GetOptimalSettings(uint targetWidth,
uint targetHeight,
NVIDIA.DLSSQuality quality,
out NVIDIA.OptimalDLSSSettingsData optimalSettings);
```

### Parameters

| Parameter | Description |
| --- | --- |
| targetWidth | Target width in pixels. |
| targetHeight | Target height in pixels. |
| quality | Current quality mode. |
| optimalSettings | Output structure, which will be filled with the recommended optimal settings data. |

### Returns

**bool**
True if the function has successfully populated optimalSettings. False if it failed.

### Description

Returns a structure containing the optimal settings for a specific target resolution and quality.
