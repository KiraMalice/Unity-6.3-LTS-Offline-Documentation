---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Texture3D.GetPixels.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Texture3D.GetPixels.html"
source_sha256: a149322d3656b243b4cb6052b8f287a1bdc620bdcb4cc23a696445f5a6d2a36b
---

# [Texture3D](Texture3D.md).GetPixels

[Switch to Manual](../Manual/class-Texture3D.md "Go to Texture3D Component in the Manual")

## Declaration

```csharp
public Color[] GetPixels(int miplevel);
```

## Declaration

```csharp
public Color[] GetPixels();
```

### Parameters

| Parameter | Description |
| --- | --- |
| miplevel | The mipmap level to get. The range is `0` through the texture's [Texture.mipmapCount](Texture-mipmapCount.md). The default value is `0`. |

### Returns

**Color[]**
An array that contains the pixel colors.

### Description

Gets the pixel color data for a mipmap level as [Color](Color.md) structs.

This method gets pixel data from the texture in CPU memory. [Texture.isReadable](Texture-isReadable.md) must be `true`.  
  
The array contains the pixels slice by slice starting at the front of the texture. Each slice contains the pixels row by row, starting at the bottom left of the texture. The size of the array is the width × height × depth of the mipmap level.  
  
Each pixel is a [Color](Color.md) struct. `GetPixels` might be slower than some other texture methods because it converts the format the texture uses into [Color](Color.md). `GetPixels` also needs to decompress compressed textures, and use memory to store the decompressed area. To get pixel data more quickly, use [GetPixelData](Texture3D.GetPixelData.md) instead.  
  
A single call to `GetPixels` is usually faster than multiple calls to [GetPixel](Texture3D.GetPixel.md), especially for large textures.  
  
If `GetPixels` fails, Unity throws an exception. `GetPixels` might fail if the array contains too much data. Use [GetPixelData](Texture3D.GetPixelData.md) instead for very large textures.  
  
You can't use `GetPixel` with textures that use Crunch texture compression. Use [GetPixels32](Texture3D.GetPixels32.md) instead.

```csharp
using UnityEngine;

public class Texture3DExample : MonoBehaviour
{
    public Texture3D source;
    public Texture3D destination;

    void Start()
    {
        // Get a copy of the color data from the source Texture3D, in high-precision float format.
        // Each element in the array represents the color data for an individual pixel.
        int sourceMipLevel = 0;
        Color[] pixels = source.GetPixels(sourceMipLevel);

        // If required, manipulate the pixels before applying them to the destination texture.
        // This example code reverses the array, which rotates the image 180 degrees.
        System.Array.Reverse(pixels, 0, pixels.Length);

        // Set the pixels of the destination Texture3D.
        int destinationMipLevel = 0;
        destination.SetPixels(pixels, destinationMipLevel);

        // Apply changes to the destination Texture3D, which uploads its data to the GPU.
        destination.Apply();
    }
}
```

Additional resources: [SetPixel](Texture3D.SetPixel.md), [SetPixels](Texture3D.SetPixels.md), [SetPixels32](Texture3D.SetPixels32.md), [GetPixel](Texture3D.GetPixel.md), [GetPixelBilinear](Texture3D.GetPixelBilinear.md), [GetPixels32](Texture3D.GetPixels32.md), [GetPixelData](Texture3D.GetPixelData.md), [Apply](Texture3D.Apply.md) functions.
