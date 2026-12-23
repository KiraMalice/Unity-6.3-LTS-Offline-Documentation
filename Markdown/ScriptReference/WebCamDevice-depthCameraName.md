---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WebCamDevice-depthCameraName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WebCamDevice-depthCameraName.html"
source_sha256: 7e41a7e427535033c3bd81d43faaf4fd63b4f6513159c9daafa62893f867ca86
---

# [WebCamDevice](WebCamDevice.md).depthCameraName

## Declaration

```csharp
public string depthCameraName;
```

### Description

A string identifier used to create a depth data based WebCamTexture.

This string is null for webcam devices that do not support depth data. For webcams with depth data support (those of kind [WebCamKind.ColorAndDepth](WebCamKind.ColorAndDepth.md)) this string is not empty. Currently, only dual back and true depth cameras on latest iOS devices support depth data.

Additional resources: [WebCamDevice.kind](WebCamDevice-kind.md), [WebCamTexture.WebCamTexture](WebCamTexture-ctor.md).
