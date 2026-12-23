---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRDisplaySubsystem.ScaledTextureWidth.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRDisplaySubsystem.ScaledTextureWidth.html"
source_sha256: 6f8fcc3cdb296b7f9f55a2b9e60dc1b34818f580639a5565838ee685731530ce
---

# [XRDisplaySubsystem](XR.XRDisplaySubsystem.md).ScaledTextureWidth

## Declaration

```csharp
public int ScaledTextureWidth(RenderTexture renderTexture);
```

### Parameters

| Parameter | Description |
| --- | --- |
| renderTexture | A scalable XR eye texture. |

### Returns

**int**
The width after dynamic scaling. If the texture was not created with both the [DynamicallyScalable](RenderTextureCreationFlags.DynamicallyScalable.md) and [EyeTexture](RenderTextureCreationFlags.EyeTexture.md) flags, or dynamic resolution is not enabled, the original width is returned.

### Description

Provides the current, scaled width of a render texture.

Render textures created with both the [DynamicallyScalable](RenderTextureCreationFlags.DynamicallyScalable.md) and [EyeTexture](RenderTextureCreationFlags.EyeTexture.md) flags are subject to scaling when dynamic resolution is active. This function returns the effective, scaled width for the current frame.   
  
If you pass in a texture that is not affected by dynamic resolution, this method returns the original width.  
  
The scaled width can be useful when you need to know the exact size of an eye texture when XR dynamic resolution is enabled.
For example, you might need the size for post-processing effects in custom shaders that use screen-space texture coordinates, to program custom XR render passes, or to create custom render pipelines.
