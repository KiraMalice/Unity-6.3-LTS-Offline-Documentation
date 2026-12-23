---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Windows.WebCam.VideoCapture.GetSupportedFrameRatesForResolution.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Windows.WebCam.VideoCapture.GetSupportedFrameRatesForResolution.html"
source_sha256: 5631b9669ef7b6bb09ecef411ceaa87ac2a08e722e1c424b3a896d65e53b3e80
---

# [VideoCapture](Windows.WebCam.VideoCapture.md).GetSupportedFrameRatesForResolution

## Declaration

```csharp
public static IEnumerable<float> GetSupportedFrameRatesForResolution(Resolution resolution);
```

### Parameters

| Parameter | Description |
| --- | --- |
| resolution | A recording resolution. |

### Returns

**IEnumerable<float>**
The frame rates at which the video can be recorded.

### Description

Returns the supported frame rates at which a video can be recorded given a resolution.

Use [VideoCapture.SupportedResolutions](Windows.WebCam.VideoCapture.SupportedResolutions.md) to get the supported web camera recording resolutions.
