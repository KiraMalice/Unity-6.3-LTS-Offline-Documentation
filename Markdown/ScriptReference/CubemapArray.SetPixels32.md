---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CubemapArray.SetPixels32.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CubemapArray.SetPixels32.html"
source_sha256: 2fccd7b76fa5a9d74d092a2cc90d5f8f2729ff1007106813d614dfb37b190f67
---

# [CubemapArray](CubemapArray.md).SetPixels32

[Switch to Manual](../Manual/class-CubemapArray.md "Go to CubemapArray Component in the Manual")

## Declaration

```csharp
public void SetPixels32(Color32[] colors,
CubemapFace face,
int arrayElement,
int miplevel);
```

## Declaration

```csharp
public void SetPixels32(Color32[] colors,
CubemapFace face,
int arrayElement);
```

### Parameters

| Parameter | Description |
| --- | --- |
| colors | The array of pixel colours to use. This is a 2D image flattened to a 1D array. |
| face | The [CubemapFace](CubemapFace.md) to write `colors` to. |
| arrayElement | The array slice to write `colors` to. |
| miplevel | The mipmap level to write `colors` to. The range is `0` through the texture's [Texture.mipmapCount](Texture-mipmapCount.md). The default value is `0`. |

### Description

Sets the pixel colors of an entire mipmap level of a face of a slice.

This method sets pixel data for the texture in CPU memory. [Texture.isReadable](Texture-isReadable.md) must be `true`, and you must call [Apply](CubemapArray.Apply.md) after `SetPixels32` to upload the changed pixels to the GPU.  
  
`colors` must contain the pixels row by row, starting at the bottom left of the face texture. The size of the array must be the width x height of the mipmap level.  
  
`SetPixels32` might be slower than some other texture methods because it converts the [Color32](Color32.md) struct into the format the texture uses. To set pixel data more quickly, use [SetPixelData](CubemapArray.SetPixelData.md) instead.  
  
You can use `SetPixels32` with the following [texture formats](TextureFormat.md):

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

For all other formats, `SetPixels32` fails. Unity throws an exception when `SetPixels32` fails.  
  
Additional resources: [SetPixels](CubemapArray.SetPixels.md), [SetPixelData](CubemapArray.SetPixelData.md), [GetPixels32](CubemapArray.GetPixels32.md), [GetPixels](CubemapArray.GetPixels.md), [Apply](CubemapArray.Apply.md), [mipmapCount](Texture-mipmapCount.md).
