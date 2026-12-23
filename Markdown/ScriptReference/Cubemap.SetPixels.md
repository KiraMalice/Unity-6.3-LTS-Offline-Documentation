---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Cubemap.SetPixels.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Cubemap.SetPixels.html"
source_sha256: 2a24a68422df4d7c30046d4f212790a5f06e9a3074bb9da10f8d34e49a66db3a
---

# [Cubemap](Cubemap.md).SetPixels

## Declaration

```csharp
public void SetPixels(Color[] colors,
CubemapFace face,
int miplevel);
```

## Declaration

```csharp
public void SetPixels(Color[] colors,
CubemapFace face);
```

### Parameters

| Parameter | Description |
| --- | --- |
| colors | The array of pixel colours to use. This is a 2D image flattened to a 1D array. |
| miplevel | The mipmap level to write `colors` to. The range is `0` through the texture's [Texture.mipmapCount](Texture-mipmapCount.md). The default value is `0`. |
| face | The [CubemapFace](CubemapFace.md) to write `colors` to. |

### Description

Sets the pixel colors of an entire mipmap level of a face.

This method sets pixel data for the texture in CPU memory. [Texture.isReadable](Texture-isReadable.md) must be `true`, and you must call [Apply](Cubemap.Apply.md) after `SetPixels` to upload the changed pixels to the GPU.  
  
[Apply](Cubemap.Apply.md) is an expensive operation because it copies all the pixels in the texture even if you've only changed some of the pixels, so change as many pixels as possible before you call it.  
  
`colors` must contain the pixels row by row, starting at the bottom left of the face texture. The size of the array must be the width × height of the mipmap level.  
  
A single call to `SetPixels` is usually faster than multiple calls to [SetPixel](Cubemap.SetPixel.md), especially for large textures.  
  
`SetPixels` might be slower than some other texture methods because it converts the [Color](Color.md) struct into the format the texture uses. To set pixel data more quickly, use [SetPixelData](Cubemap.SetPixelData.md) instead.  
  
You can use `SetPixels` with the following [texture formats](TextureFormat.md):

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

For all other formats, `SetPixels` fails. Unity throws an exception when `SetPixels` fails.  
  
Additional resources: [GetPixels](Cubemap.GetPixels.md), [SetPixelData](Cubemap.SetPixelData.md), [Apply](Cubemap.Apply.md), [mipmapCount](Texture-mipmapCount.md).

```csharp
// copy a texture to the +X face of a cubemap

using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public Cubemap c;
    public Texture2D t;
    private Color[] CubeMapColors;

    void Example()
    {
        CubeMapColors = t.GetPixels();
        c.SetPixels(CubeMapColors, CubemapFace.PositiveX);
        c.Apply();
    }
}
```
