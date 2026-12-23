---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CubemapArray.SetPixels.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CubemapArray.SetPixels.html"
source_sha256: e793f64159d21be9adc539e972c89f28e668def2923a815db9460aff154d40ef
---

# [CubemapArray](CubemapArray.md).SetPixels

[Switch to Manual](../Manual/class-CubemapArray.md "Go to CubemapArray Component in the Manual")

## Declaration

```csharp
public void SetPixels(Color[] colors,
CubemapFace face,
int arrayElement,
int miplevel);
```

## Declaration

```csharp
public void SetPixels(Color[] colors,
CubemapFace face,
int arrayElement);
```

### Parameters

| Parameter | Description |
| --- | --- |
| colors | The array of pixel colours to use. This is a 2D image flattened to a 1D array. |
| miplevel | The mipmap level to write `colors` to. The range is `0` through the texture's [Texture.mipmapCount](Texture-mipmapCount.md). The default value is `0`. |
| face | The [CubemapFace](CubemapFace.md) to write `colors` to. |
| arrayElement | The array slice to write `colors` to. |

### Description

Sets the pixel colors of an entire mipmap level of a face of a slice.

This method sets pixel data for the texture in CPU memory. [Texture.isReadable](Texture-isReadable.md) must be `true`, and you must call [Apply](CubemapArray.Apply.md) after `SetPixels` to upload the changed pixels to the GPU.  
  
[Apply](CubemapArray.Apply.md) is an expensive operation because it copies all the pixels in the texture even if you've only changed some of the pixels, so change as many pixels as possible before you call it.  
  
`colors` must contain the pixels row by row, starting at the bottom left of the face texture. The size of the array must be the width × height of the mipmap level.  
  
`SetPixels` might be slower than some other texture methods because it converts the [Color](Color.md) struct into the format the texture uses. To set pixel data more quickly, use [SetPixelData](CubemapArray.SetPixelData.md) instead.  
  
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
  
Additional resources: [GetPixels](CubemapArray.GetPixels.md), [SetPixels32](CubemapArray.SetPixels32.md), [SetPixelData](CubemapArray.SetPixelData.md), [Apply](CubemapArray.Apply.md), [mipmapCount](Texture-mipmapCount.md).
