---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ShadingRateImage.GetRenderTextureDescriptor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ShadingRateImage.GetRenderTextureDescriptor.html"
source_sha256: f4ec32dcb0d2200712dce6a197956385c41a7bbc4f6b9956db4abe2114453294
---

# [ShadingRateImage](Rendering.ShadingRateImage.md).GetRenderTextureDescriptor

## Declaration

```csharp
public static RenderTextureDescriptor GetRenderTextureDescriptor(int width,
int height,
int volumeDepth,
Rendering.TextureDimension textureDimension);
```

### Parameters

| Parameter | Description |
| --- | --- |
| width | Width of shading rate image |
| height | Height of shading rate image |
| volumeDepth | The number of slices of the shading rate image. The default value is 1. |
| textureDimension | Dimensionality of the resulting shading rate image. The default value is Rendering.TextureDimension.2D |

### Returns

**RenderTextureDescriptor**
The render texture descriptor compatible for shading rate image.

### Description

Utility function to create a RenderTextureDescriptor compatible with a shading rate image. This function does not perform the conversion from pixel to tile.
