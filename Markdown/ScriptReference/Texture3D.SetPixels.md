---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Texture3D.SetPixels.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Texture3D.SetPixels.html"
source_sha256: 690e8c62445736b71bb98ec4cde5cdfe2a230f6d4d2d33b55e6e86cf4e26a0f4
---

# [Texture3D](Texture3D.md).SetPixels

[Switch to Manual](../Manual/class-Texture3D.md "Go to Texture3D Component in the Manual")

## Declaration

```csharp
public void SetPixels(Color[] colors,
int miplevel);
```

## Declaration

```csharp
public void SetPixels(Color[] colors);
```

### Parameters

| Parameter | Description |
| --- | --- |
| colors | The array of pixel colours to use. This is a 3D texture flattened to a 1D array. |
| miplevel | The mipmap level to write `colors` to. The range is `0` through the texture's [Texture.mipmapCount](Texture-mipmapCount.md). The default value is `0`. |

### Description

Sets the pixel colors of an entire mipmap level.

This method sets pixel data for the texture in CPU memory. [Texture.isReadable](Texture-isReadable.md) must be `true`, and you must call [Apply](Texture3D.Apply.md) after `SetPixels` to upload the changed pixels to the GPU.  
  
[Apply](Texture3D.Apply.md) is an expensive operation because it copies all the pixels in the texture even if you've only changed some of the pixels, so change as many pixels as possible before you call it.  
  
`colors` must contain the pixels slice by slice starting at the front of the texture. Each slice must contain the pixels row by row, starting at the bottom left of the texture. The size of the array must be the width × height × depth of the mipmap level.  
  
A single call to `SetPixels` is usually faster than multiple calls to [SetPixel](Texture3D.SetPixel.md), especially for large textures.  
  
`SetPixels` might be slower than some other texture methods because it converts the [Color](Color.md) struct into the format the texture uses. To set pixel data more quickly, use [SetPixelData](Texture3D.SetPixelData.md) instead.  
  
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
  
Additional resources: [GetPixels](Texture3D.GetPixels.md), [SetPixels32](Texture3D.SetPixels32.md), [SetPixelData](Texture3D.SetPixelData.md), [Apply](Texture3D.Apply.md), [mipmapCount](Texture-mipmapCount.md).
