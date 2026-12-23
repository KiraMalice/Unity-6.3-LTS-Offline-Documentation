---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRDisplaySubsystem.ScaledTextureHeight.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRDisplaySubsystem.ScaledTextureHeight.html"
source_sha256: c4b550c5c18381e43ca913fe6fdbbb1d32062c148ae034a7fddd22bb29a00de2
---

# [XRDisplaySubsystem](XR.XRDisplaySubsystem.md).ScaledTextureHeight

## Declaration

```csharp
public int ScaledTextureHeight(RenderTexture renderTexture);
```

### Parameters

| Parameter | Description |
| --- | --- |
| renderTexture | A scalable XR eye texture. |

### Returns

**int**
The height after dynamic scaling. If the texture was not created with both the [DynamicallyScalable](RenderTextureCreationFlags.DynamicallyScalable.md) and [EyeTexture](RenderTextureCreationFlags.EyeTexture.md) flags, or dynamic resolution is not enabled, the original height is returned.

### Description

Provides the current, scaled height of a render texture.

Render textures created with both the [DynamicallyScalable](RenderTextureCreationFlags.DynamicallyScalable.md) and [EyeTexture](RenderTextureCreationFlags.EyeTexture.md) flags are subject to scaling when dynamic resolution is active. This function returns the effective, scaled height for the current frame.   
  
If you pass in a texture that is not affected by dynamic resolution, this method returns the original height.  
  
The scaled height can be useful when you need to know the exact size of an eye texture when XR dynamic resolution is enabled.
For example, you might need the size for post-processing effects in custom shaders that use screen-space texture coordinates, to program custom XR render passes, or to create custom render pipelines.
