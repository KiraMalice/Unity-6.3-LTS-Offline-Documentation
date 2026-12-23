---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WebCamDevice-availableResolutions.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WebCamDevice-availableResolutions.html"
source_sha256: 4e46274d24b3d897bbc9961737af1c38d035f78949132c51d357c687e68806c9
---

# [WebCamDevice](WebCamDevice.md).availableResolutions

## Declaration

```csharp
public Resolution[] availableResolutions;
```

### Description

Possible [WebCamTexture](WebCamTexture.md) resolutions for this device.

Available on **iOS** and **Android** only. Returns null for other platforms.  
  
**Note:** For webcams with depth data support (those of kind [WebCamKind.ColorAndDepth](WebCamKind.ColorAndDepth.md)) this array consists of one element only - resolution of the depth data based texture.

Additional resources: [Resolution](Resolution.md), [WebCamTexture.WebCamTexture](WebCamTexture-ctor.md).
