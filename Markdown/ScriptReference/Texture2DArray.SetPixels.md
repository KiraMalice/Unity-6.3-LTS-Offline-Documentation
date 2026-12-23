---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Texture2DArray.SetPixels.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Texture2DArray.SetPixels.html"
source_sha256: 675faae0e16a18c522184f26eed2945e091dd5ad2c16002ed5cfb22065b23570
---

# [Texture2DArray](Texture2DArray.md).SetPixels

[Switch to Manual](../Manual/class-Texture2DArray.md "Go to Texture2DArray Component in the Manual")

## Declaration

```csharp
public void SetPixels(Color[] colors,
int arrayElement,
int miplevel);
```

## Declaration

```csharp
public void SetPixels(Color[] colors,
int arrayElement);
```

### Parameters

| Parameter | Description |
| --- | --- |
| colors | The array of pixel colours to use. This is a 2D image flattened to a 1D array. |
| arrayElement | The array slice to write to. |
| miplevel | The mipmap level to write `colors` to. The range is `0` through the texture's [Texture.mipmapCount](Texture-mipmapCount.md). The default value is `0`. |

### Description

Sets the pixel colors of an entire mipmap level of a slice.

This method sets pixel data for the texture in CPU memory. [Texture.isReadable](Texture-isReadable.md) must be `true`, and you must call [Apply](Texture2DArray.Apply.md) after `SetPixels` to upload the changed pixels to the GPU.  
  
[Apply](Texture2DArray.Apply.md) is an expensive operation because it copies all the pixels in the texture even if you've only changed some of the pixels, so change as many pixels as possible before you call it.  
  
`colors` must contain the pixels row by row, starting at the bottom left of the texture. The size of the array must be the width × height of the mipmap level.  
  
`SetPixels` might be slower than some other texture methods because it converts the [Color](Color.md) struct into the format the texture uses. To set pixel data more quickly, use [SetPixelData](Texture2DArray.SetPixelData.md) instead.  
  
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
  
Additional resources: [GetPixels](Texture2DArray.GetPixels.md), [SetPixels32](Texture2DArray.SetPixels32.md), [SetPixelData](Texture2DArray.SetPixelData.md), [Apply](Texture2DArray.Apply.md), [mipmapCount](Texture-mipmapCount.md).
