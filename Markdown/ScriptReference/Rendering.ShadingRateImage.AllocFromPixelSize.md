---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ShadingRateImage.AllocFromPixelSize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ShadingRateImage.AllocFromPixelSize.html"
source_sha256: dc3587fe56ef045c4a6f6f61235cb54acf32d4bb1958cb94f877b4ba81e10a12
---

# [ShadingRateImage](Rendering.ShadingRateImage.md).AllocFromPixelSize

## Declaration

```csharp
public static RenderTexture AllocFromPixelSize(ref RenderTextureDescriptor rtDesc);
```

### Parameters

| Parameter | Description |
| --- | --- |
| rtDesc | Render texture descriptor where width and height are in pixels. |

### Returns

**RenderTexture**
The shading rate image for the given size as a render texture.

### Description

Creates a shading rate image. This function performs the conversion from pixel to tile before the allocation.
