---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Texture3D.GetPixels32.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Texture3D.GetPixels32.html"
source_sha256: 2d41dfd9878fb64bde24b181d312be9ba278b28c052454cb30c28ce32aed49e7
---

# [Texture3D](Texture3D.md).GetPixels32

[Switch to Manual](../Manual/class-Texture3D.md "Go to Texture3D Component in the Manual")

## Declaration

```csharp
public Color32[] GetPixels32(int miplevel);
```

## Declaration

```csharp
public Color32[] GetPixels32();
```

### Parameters

| Parameter | Description |
| --- | --- |
| miplevel | The mipmap level to get. The range is `0` through the texture's [Texture.mipmapCount](Texture-mipmapCount.md). The default value is `0`. |

### Returns

**Color32[]**
An array that contains the pixel colors.

### Description

Gets the pixel color data for a mipmap level as [Color32](Color32.md) structs.

This method gets pixel data from the texture in CPU memory. [Texture.isReadable](Texture-isReadable.md) must be `true`.  
  
The array contains the pixels slice by slice starting at the front of the texture. Each slice contains the pixels row by row, starting at the bottom left of the texture. The size of the array is the width × height × depth of the mipmap level.  
  
Each pixel is a [Color32](Color32.md) struct. `GetPixels32` might be slower than some other texture methods because it converts the format the texture uses into [Color32](Color32.md). To get pixel data more quickly, use [GetPixelData](Texture3D.GetPixelData.md) instead.  
  
A single call to `GetPixels32` is usually faster than multiple calls to [GetPixel](Texture3D.GetPixel.md), especially for large textures.  
  
If `GetPixels32` fails, Unity throws an exception. `GetPixels32` might fail if the array contains too much data. Use [GetPixelData](Texture3D.GetPixelData.md) instead for very large textures.

```csharp
using UnityEngine;

public class Texture3DExample : MonoBehaviour
{
    public Texture3D source;
    public Texture3D destination;

    void Start()
    {
        // Get a copy of the color data from the source Texture3D, in lower-precision int format.
        // Each element in the array represents the color data for an individual pixel.
        int sourceMipLevel = 0;
        Color32[] pixels = source.GetPixels32(sourceMipLevel);

        // If required, manipulate the pixels before applying them to the destination texture.
        // This example code reverses the array, which rotates the image 180 degrees.
        System.Array.Reverse(pixels, 0, pixels.Length);

        // Set the pixels of the destination Texture3D.
        int destinationMipLevel = 0;
        destination.SetPixels32(pixels, destinationMipLevel);

        // Apply changes to the destination Texture3D, which uploads its data to the GPU.
        destination.Apply();
    }
}
```

Additional resources: [SetPixel](Texture3D.SetPixel.md), [SetPixels](Texture3D.SetPixels.md), [SetPixels32](Texture3D.SetPixels32.md), [GetPixel](Texture3D.GetPixel.md), [GetPixelBilinear](Texture3D.GetPixelBilinear.md), [GetPixels](Texture3D.GetPixels.md), [GetPixelData](Texture3D.GetPixelData.md), [Apply](Texture3D.Apply.md) functions.
