---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Texture2D.SetPixel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Texture2D.SetPixel.html"
source_sha256: 8b961b0e5fd762b98925ed9a541d9bbb12b4cff4078b413640595c3456876894
---

# [Texture2D](Texture2D.md).SetPixel

## Declaration

```csharp
public void SetPixel(int x,
int y,
Color color,
int mipLevel = 0);
```

### Parameters

| Parameter | Description |
| --- | --- |
| x | The x coordinate of the pixel to set. The range is `0` through (texture width - 1). |
| y | The y coordinate of the pixel to set. The range is `0` through (texture height - 1). |
| color | The color to set. |
| mipLevel | The mipmap level to write to. The range is `0` through the texture's [Texture.mipmapCount](Texture-mipmapCount.md). The default value is `0`. |

### Description

Sets the pixel color at coordinates (`x`,`y`).

This method sets pixel data for the texture in CPU memory. [Texture.isReadable](Texture-isReadable.md) must be `true`, and you must call [Apply](Texture2D.Apply.md) after `SetPixel` to upload the changed pixels to the GPU.  
  
[Apply](Texture2D.Apply.md) is an expensive operation because it copies all the pixels in the texture even if you've only changed some of the pixels, so change as many pixels as possible before you call it.  
  
`SetPixel` might be slower than some other texture methods because it converts the [Color](Color.md) struct into the format the texture uses. To set pixel data more quickly, use [SetPixelData](Texture2D.SetPixelData.md) instead.  
  
The lower left corner is (0, 0). If the pixel coordinate is outside the texture's dimensions, Unity clamps or repeats it, depending on the texture's [TextureWrapMode](TextureWrapMode.md).  
  
If you need to get a large block of pixels, it might be faster to use [SetPixels32](Texture2D.SetPixels32.md).  
  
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
  
Additional resources: [SetPixels](Texture2D.SetPixels.md), [SetPixelData](Texture2D.SetPixelData.md), [GetPixel](Texture2D.GetPixel.md), [Apply](Texture2D.Apply.md).

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        Texture2D texture = new Texture2D(128, 128);
        GetComponent<Renderer>().material.mainTexture = texture;

        for (int y = 0; y < texture.height; y++)
        {
            for (int x = 0; x < texture.width; x++)
            {
                Color color = ((x & y) != 0 ? Color.white : Color.gray);
                texture.SetPixel(x, y, color);
            }
        }
        texture.Apply();
    }
}
```
