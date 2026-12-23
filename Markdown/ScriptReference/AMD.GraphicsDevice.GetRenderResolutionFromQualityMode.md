---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AMD.GraphicsDevice.GetRenderResolutionFromQualityMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AMD.GraphicsDevice.GetRenderResolutionFromQualityMode.html"
source_sha256: 68ea1d183ff286235c49fbefc22f9f8b624f02fd64ff11c5aaa6122e316eb6c3
---

# [GraphicsDevice](AMD.GraphicsDevice.md).GetRenderResolutionFromQualityMode

## Declaration

```csharp
public bool GetRenderResolutionFromQualityMode(AMD.FSR2Quality qualityMode,
uint displayWidth,
uint displayHeight,
out uint renderWidth,
out uint renderHeight);
```

### Parameters

| Parameter | Description |
| --- | --- |
| qualityMode | The input quality mode. See [FSR2Quality](AMD.FSR2Quality.md) for the list of quality modes. |
| displayWidth | The input display resolution width. |
| displayHeight | The input display resolution height. |
| renderWidth | The output resolution width calculated. |
| renderHeight | The output resolution height calculated. |

### Returns

**bool**
Returns true on success. False otherwise.

### Description

Queries the resolution configuration from a specified quality mode preset.
