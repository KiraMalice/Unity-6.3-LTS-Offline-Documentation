---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Texture3D.GetPixel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Texture3D.GetPixel.html"
source_sha256: 26fbd3f2f4f7f5729fa1fab9d0376bfd9e7b13ae811bd86adb1a9f390d9e431e
---

# [Texture3D](Texture3D.md).GetPixel

[Switch to Manual](../Manual/class-Texture3D.md "Go to Texture3D Component in the Manual")

## Declaration

```csharp
public Color GetPixel(int x,
int y,
int z,
int mipLevel = 0);
```

### Parameters

| Parameter | Description |
| --- | --- |
| x | The x coordinate of the pixel to get. The range is `0` through the (texture width - 1). |
| y | The y coordinate of the pixel to get. The range is `0` through the (texture height - 1). |
| z | The z coordinate of the pixel to get. The range is `0` through the (texture depth - 1). |
| mipLevel | The mipmap level to sample. The range is `0` through the texture's [Texture.mipmapCount](Texture-mipmapCount.md). The default value is `0`. |

### Returns

**Color**
The pixel color.

### Description

Gets the pixel color at coordinates (`x`, `y`, `z`).

This method gets pixel data from the texture in CPU memory. [Texture.isReadable](Texture-isReadable.md) must be `true`.  
  
The lower left corner is (0, 0, 0). If the pixel coordinate is outside the texture's dimensions, Unity clamps or repeats it, depending on the texture's [TextureWrapMode](TextureWrapMode.md).  
  
`GetPixel` might be slower than some other texture methods because it converts the format the texture uses into [Color](Color.md). `GetPixel` also needs to decompress compressed textures, and use memory to store the decompressed area. To get pixel data more quickly, use [GetPixelData](Texture3D.GetPixelData.md) instead.  
  
If you need to get a large block of pixels, it might be faster to use [GetPixels32](Texture3D.GetPixels32.md) or [GetPixels](Texture3D.GetPixels.md).  
  
You can't use `GetPixel` with textures that use Crunch texture compression.  
  
Additional resources: [GetPixels32](Texture3D.GetPixels32.md), [GetPixels](Texture3D.GetPixels.md), [SetPixel](Texture3D.SetPixel.md), [GetPixelBilinear](Texture3D.GetPixelBilinear.md).
