---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Texture3D.GetPixelBilinear.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Texture3D.GetPixelBilinear.html"
source_sha256: c014a54a3a0ae4b7ac69d4b1cedfd57521181874fe03058e06ae0f9bac370488
---

# [Texture3D](Texture3D.md).GetPixelBilinear

[Switch to Manual](../Manual/class-Texture3D.md "Go to Texture3D Component in the Manual")

## Declaration

```csharp
public Color GetPixelBilinear(float u,
float v,
float w,
int mipLevel = 0);
```

### Parameters

| Parameter | Description |
| --- | --- |
| u | The u coordinate of the pixel to get. |
| v | The v coordinate of the pixel to get. |
| w | The w coordinate of the pixel to get. |
| mipLevel | The mipmap level to read from. The range is `0` through the texture's [Texture.mipmapCount](Texture-mipmapCount.md). The default value is `0`. |

### Returns

**Color**
The pixel color.

### Description

Gets the filtered pixel color at the normalized coordinates (`u`, `v`, `w`).

This method gets pixel data from the texture in CPU memory. [Texture.isReadable](Texture-isReadable.md) must be `true`.  
  
Unity uses bilinear filtering to return the pixel color.  
  
The lower left corner is (0, 0, 0). If the pixel coordinate is outside the texture's dimensions, Unity clamps or repeats it, depending on the texture's [TextureWrapMode](TextureWrapMode.md).  
  
You can't use `GetPixelBilinear` with textures that use Crunch texture compression. Use [GetPixels32](Texture3D.GetPixels32.md) instead.  
  
Additional resources: [GetPixel](Texture3D.GetPixel.md).
