---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Texture2D.GetPixel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Texture2D.GetPixel.html"
source_sha256: 1fa04f71b3c842c5e87e4cade9c6b5da1cadf413c48c83d6ee4eeed466a3e1ea
---

# [Texture2D](Texture2D.md).GetPixel

## Declaration

```csharp
public Color GetPixel(int x,
int y,
int mipLevel = 0);
```

### Parameters

| Parameter | Description |
| --- | --- |
| x | The x coordinate of the pixel to get. The range is `0` through (texture width - 1). |
| y | The y coordinate of the pixel to get. The range is `0` through (texture height - 1). |
| mipLevel | The mipmap level to sample. The range is `0` through the texture's [Texture.mipmapCount](Texture-mipmapCount.md). The default value is `0`. |

### Returns

**Color**
The pixel color.

### Description

Gets the pixel color at coordinates (`x`, `y`).

This method gets pixel data from the texture in CPU memory. [Texture.isReadable](Texture-isReadable.md) must be `true`.  
  
The lower left corner is (0, 0). If the pixel coordinate is outside the texture's dimensions, Unity clamps or repeats it, depending on the texture's [TextureWrapMode](TextureWrapMode.md).  
  
`GetPixel` might be slower than some other texture methods because it converts the format the texture uses into [Color](Color.md). `GetPixel` also needs to decompress compressed textures, and use memory to store the decompressed area. To get pixel data more quickly, use [GetPixelData](Texture2D.GetPixelData.md) instead.  
  
If you need to get a large block of pixels, it might be faster to use [GetPixels32](Texture2D.GetPixels32.md) or [GetPixels](Texture2D.GetPixels.md).  
  
You can't use `GetPixel` with textures that use Crunch texture compression.  
  
Additional resources: [GetPixels32](Texture2D.GetPixels32.md), [GetPixels](Texture2D.GetPixels.md), [SetPixel](Texture2D.SetPixel.md), [GetPixelBilinear](Texture2D.GetPixelBilinear.md).

```csharp
// Sets the y coordinate of the transform to follow a heightmap

using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public Texture2D heightmap;
    public Vector3 size = new Vector3(100, 10, 100);

    void Update()
    {
        int x = Mathf.FloorToInt(transform.position.x / size.x * heightmap.width);
        int z = Mathf.FloorToInt(transform.position.z / size.z * heightmap.height);
        Vector3 pos = transform.position;
        pos.y = heightmap.GetPixel(x, z).grayscale * size.y;
        transform.position = pos;
    }
}
```
