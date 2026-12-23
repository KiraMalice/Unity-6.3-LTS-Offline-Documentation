---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Cubemap.SetPixel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Cubemap.SetPixel.html"
source_sha256: 7293f7a58d9e9c04b17dcaaee6476deb1a298068381b6a99a950f311f1537302
---

# [Cubemap](Cubemap.md).SetPixel

## Declaration

```csharp
public void SetPixel(CubemapFace face,
int x,
int y,
Color color,
int mip = 0);
```

### Parameters

| Parameter | Description |
| --- | --- |
| x | The x coordinate of the pixel to set. The range is `0` through (texture width - 1). |
| y | The y coordinate of the pixel to set. The range is `0` through (texture height - 1). |
| color | The color to set. |
| mip | The mipmap level to write to. The range is `0` through the texture's [Texture.mipmapCount](Texture-mipmapCount.md). The default value is `0`. |
| face | The [CubemapFace](CubemapFace.md) to write to. |

### Description

Sets the pixel color at coordinates (`x`,`y`).

This method sets pixel data for the texture in CPU memory. [Texture.isReadable](Texture-isReadable.md) must be `true`, and you must call [Apply](Cubemap.Apply.md) after `SetPixel` to upload the changed pixels to the GPU.  
  
[Apply](Cubemap.Apply.md) is an expensive operation because it copies all the pixels in the texture even if you've only changed some of the pixels, so change as many pixels as possible before you call it.  
  
`SetPixel` might be slower than some other texture methods because it converts the [Color](Color.md) struct into the format the texture uses. To set pixel data more quickly, use [SetPixelData](Cubemap.SetPixelData.md) instead.  
  
The lower left corner of a face is (0, 0). If the pixel coordinate is outside the texture's dimensions, Unity clamps or repeats it, depending on the texture's [TextureWrapMode](TextureWrapMode.md).  
  
If you need to get a large block of pixels, it might be faster to use [SetPixels](Cubemap.SetPixels.md).  
  
You can use `SetPixel` with the following [texture formats](TextureFormat.md):

- Alpha8
- ARGB32
- ARGB4444
- BGRA32
- R16
- R16\_SIGNED
- R8
- R8\_SIGNED
- RFloat
- RG16
- RG16\_SIGNED
- RG32
- RG32\_SIGNED
- RGB24
- RGB24\_SIGNED
- RGB48
- RGB48\_SIGNED
- RGB565
- RGB9e5Float
- RGBA32
- RGBA32\_SIGNED
- RGBA4444
- RGBA64
- RGBA64\_SIGNED
- RGBAFloat
- RGBAHalf
- RGFloat
- RGHalf
- RHalf

For all other formats, Unity ignores `SetPixel`.  
  
Additional resources: [SetPixels](Cubemap.SetPixels.md), [SetPixelData](Cubemap.SetPixelData.md), [GetPixel](Cubemap.GetPixel.md), [Apply](Cubemap.Apply.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    public Cubemap cubeMap;

    void Start()
    {
        // Set the pixel at (0,0) of the +X face red.
        cubeMap.SetPixel(CubemapFace.PositiveX, 0, 0, Color.red);
        cubeMap.Apply(); // Apply the stuff done to the Cubemap.
    }
}
```
