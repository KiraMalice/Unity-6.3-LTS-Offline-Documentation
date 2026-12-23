---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WebCamTexture-requestedHeight.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WebCamTexture-requestedHeight.html"
source_sha256: 494bb644eaf50dca1830cf4af0b9a5e4ca6e9028f5ed21706d031f386338ba13
---

# [WebCamTexture](WebCamTexture.md).requestedHeight

## Declaration

```csharp
public int requestedHeight;
```

### Description

Set the requested height of the camera device.

It will use a closest resolution to the one requested which is supported by the camera.
The requested values only have an effect when set while the camera is not running.
