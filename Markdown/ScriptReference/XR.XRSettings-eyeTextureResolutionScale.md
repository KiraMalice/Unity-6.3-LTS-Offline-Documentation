---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRSettings-eyeTextureResolutionScale.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRSettings-eyeTextureResolutionScale.html"
source_sha256: cdb42be5b600c931271a8e6cfb6699ae8e119fc447a0ce4b8cb36cc93ae00a82
---

# [XRSettings](XR.XRSettings.md).eyeTextureResolutionScale

## Declaration

```csharp
public static float eyeTextureResolutionScale;
```

### Description

Controls the actual size of eye textures as a multiplier of the device's default resolution.

A value of 1.0 will use the default eye texture resolution specified by the XR device. Values less than 1.0 will use lower resolution eye textures, which may improve performance at the expense of a less sharp image. Values greater than 1.0 will use higher resolution eye textures, resulting in a potentially sharper image at a cost to performance and increased memory usage.  
  
When this property is changed, eye textures are always reallocated, which can be an expensive operation. For dynamically changing eye render resolution on the fly, consider using [XRSettings.renderViewportScale](XR.XRSettings-renderViewportScale.md) instead.
