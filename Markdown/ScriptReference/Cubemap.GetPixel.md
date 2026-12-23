---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Cubemap.GetPixel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Cubemap.GetPixel.html"
source_sha256: 3a70a4680b2e0d2def6b064b16d4e690f56efdd84eae6c2f766f012ecece1a69
---

# [Cubemap](Cubemap.md).GetPixel

## Declaration

```csharp
public Color GetPixel(CubemapFace face,
int x,
int y,
int mip = 0);
```

### Parameters

| Parameter | Description |
| --- | --- |
| x | The x coordinate of the pixel to get. The range is `0` through (texture width - 1). |
| y | The y coordinate of the pixel to get. The range is `0` through (texture height - 1). |
| mip | The mipmap level to sample. The range is `0` through the texture's [Texture.mipmapCount](Texture-mipmapCount.md). The default value is `0`. |
| face | The [CubemapFace](CubemapFace.md) to sample. |

### Returns

**Color**
The pixel color.

### Description

Gets the pixel color at coordinates (`x`, `y`).

This method gets pixel data from the texture in CPU memory. [Texture.isReadable](Texture-isReadable.md) must be `true`.  
  
The lower left corner of a face is (0, 0). If the pixel coordinate is outside the texture's dimensions, Unity clamps or repeats it, depending on the texture's [TextureWrapMode](TextureWrapMode.md).  
  
`GetPixel` might be slower than some other texture methods because it converts the format the texture uses into [Color](Color.md). `GetPixel` also needs to decompress compressed textures, and use memory to store the decompressed area. To get pixel data more quickly, use [GetPixelData](Cubemap.GetPixelData.md) instead.  
  
If you need to get a large block of pixels, it might be faster to use [GetPixels](Cubemap.GetPixels.md).  
  
You can't use `GetPixel` with textures that use Crunch texture compression.  
  
Additional resources: [GetPixels](Cubemap.GetPixels.md), [SetPixel](Cubemap.SetPixel.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    public Cubemap texture;

    void Start()
    {
        // prints the color of the pixel at (0,0) of the +X face
        Debug.Log(texture.GetPixel(CubemapFace.PositiveX, 0, 0));
    }
}
```
