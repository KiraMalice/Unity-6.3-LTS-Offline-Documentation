---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CubemapArray.GetPixels32.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CubemapArray.GetPixels32.html"
source_sha256: 6959b6f70bd9baa1988ec4df3d448a036fb0ae5055bc8d9c3bbe85565a7f9d9e
---

# [CubemapArray](CubemapArray.md).GetPixels32

[Switch to Manual](../Manual/class-CubemapArray.md "Go to CubemapArray Component in the Manual")

## Declaration

```csharp
public Color32[] GetPixels32(CubemapFace face,
int arrayElement,
int miplevel);
```

## Declaration

```csharp
public Color32[] GetPixels32(CubemapFace face,
int arrayElement);
```

### Parameters

| Parameter | Description |
| --- | --- |
| face | The [CubemapFace](CubemapFace.md) to read pixel data from. |
| arrayElement | The array slice to read pixel data from. |
| miplevel | The mipmap level to get. The range is `0` through the texture's [Texture.mipmapCount](Texture-mipmapCount.md). The default value is `0`. |

### Returns

**Color32[]**
An array that contains the pixel colors.

### Description

Gets the pixel color data for a mipmap level of a face of a slice as [Color32](Color32.md) structs.

This method gets pixel data from the texture in CPU memory. [Texture.isReadable](Texture-isReadable.md) must be `true`.  
  
The array contains the pixels row by row, starting at the bottom left of the face texture. The size of the array is the width × height of the mipmap level.  
  
Each pixel is a [Color32](Color32.md) struct. `GetPixels32` might be slower than some other texture methods because it converts the format the texture uses into [Color32](Color32.md). To get pixel data more quickly, use [GetPixelData](CubemapArray.GetPixelData.md) instead.  
  
If `GetPixels32` fails, Unity throws an exception. `GetPixels32` might fail if the array contains too much data. Use [GetPixelData](CubemapArray.GetPixelData.md) instead for very large textures.

```csharp
using UnityEngine;

public class CubemapArrayExample : MonoBehaviour
{
    public CubemapArray source;
    public CubemapArray destination;

    void Start()
    {
        // Get a copy of the color data from the source CubemapArray, in lower-precision int format.
        // Each element in the array represents the color data for an individual pixel.
        CubemapFace sourceFace = CubemapFace.PositiveX;
        int sourceSlice = 0;
        int sourceMipLevel = 0;
        Color32[] pixels = source.GetPixels32(sourceFace, sourceSlice, sourceMipLevel);

        // If required, manipulate the pixels before applying them to the destination texture.
        // This example code reverses the array, which rotates the image 180 degrees.
        System.Array.Reverse(pixels, 0, pixels.Length);

        // Set the pixels of the destination CubemapArray.
        CubemapFace destinationFace = CubemapFace.PositiveX;
        int destinationSlice = 0;
        int destinationMipLevel = 0;
        destination.SetPixels32(pixels, destinationFace, destinationSlice, destinationMipLevel);

        // Apply changes to the destination CubemapArray, which uploads its data to the GPU.
        destination.Apply();
    }
}
```

Additional resources: [GetPixels](CubemapArray.GetPixels.md), [GetPixelData](CubemapArray.GetPixelData.md), [SetPixels32](CubemapArray.SetPixels32.md), [Graphics.CopyTexture](Graphics.CopyTexture.md).
