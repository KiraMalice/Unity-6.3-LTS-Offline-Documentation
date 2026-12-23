---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRSettings-eyeTextureHeight.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRSettings-eyeTextureHeight.html"
source_sha256: ac9d5361b5fabb01a18931be64765f4f03c1dc4d91f0e23f6d9e1d60a1cfa15c
---

# [XRSettings](XR.XRSettings.md).eyeTextureHeight

## Declaration

```csharp
public static int eyeTextureHeight;
```

### Description

The current height of an eye texture for the loaded device.

This value will be the product of the default eye texture size for the HMD and [XRSettings.eyeTextureResolutionScale](XR.XRSettings-eyeTextureResolutionScale.md). If XR isn't enabled this value will be zero.
