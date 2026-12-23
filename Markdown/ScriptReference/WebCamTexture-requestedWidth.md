---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WebCamTexture-requestedWidth.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WebCamTexture-requestedWidth.html"
source_sha256: b8e119c5057d74f2a965629c53aa0be096e37281800db5cda282c29c5e1f4d2a
---

# [WebCamTexture](WebCamTexture.md).requestedWidth

## Declaration

```csharp
public int requestedWidth;
```

### Description

Set the requested width of the camera device.

It will use a closest resolution to the one requested which is supported by the camera.
The requested values only have an effect when set while the camera is not running.
