---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRSettings-eyeTextureWidth.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRSettings-eyeTextureWidth.html"
source_sha256: d5a2d41bbb88d6e16b2f17074a069c31545e5f6bd20c49b02a7911e4781cfa45
---

# [XRSettings](XR.XRSettings.md).eyeTextureWidth

## Declaration

```csharp
public static int eyeTextureWidth;
```

### Description

The current width of an eye texture for the loaded device.

This value will be the product of the default eye texture size for the HMD and [XRSettings.eyeTextureResolutionScale](XR.XRSettings-eyeTextureResolutionScale.md). If XR isn't enabled this value will be zero.
