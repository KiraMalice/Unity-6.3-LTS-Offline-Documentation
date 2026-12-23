---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Texture2DArray.GetPixels.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Texture2DArray.GetPixels.html"
source_sha256: 8a309407fa5073101cf3aa15a0e72cbfd1e8520af653b30603c084aa5cc0af06
---

# [Texture2DArray](Texture2DArray.md).GetPixels

[Switch to Manual](../Manual/class-Texture2DArray.md "Go to Texture2DArray Component in the Manual")

## Declaration

```csharp
public Color[] GetPixels(int arrayElement,
int miplevel);
```

## Declaration

```csharp
public Color[] GetPixels(int arrayElement);
```

### Parameters

| Parameter | Description |
| --- | --- |
| arrayElement | The array slice to read pixel data from. |
| miplevel | The mipmap level to get. The range is `0` through the texture's [Texture.mipmapCount](Texture-mipmapCount.md). The default value is `0`. |

### Returns

**Color[]**
An array that contains the pixel colors.

### Description

Gets the pixel color data for a mipmap level of a slice as [Color](Color.md) structs.

This method gets pixel data from the texture in CPU memory. [Texture.isReadable](Texture-isReadable.md) must be `true`.  
  
The array contains the pixels row by row, starting at the bottom left of the texture. The size of the array is the width × height of the mipmap level.  
  
Each pixel is a [Color](Color.md) struct. `GetPixels` might be slower than some other texture methods because it converts the format the texture uses into [Color](Color.md). `GetPixels` also needs to decompress compressed textures, and use memory to store the decompressed area. To get pixel data more quickly, use [GetPixelData](Texture2DArray.GetPixelData.md) instead.  
  
If `GetPixels` fails, Unity throws an exception. `GetPixels` might fail if the array contains too much data. Use [GetPixelData](Texture2DArray.GetPixelData.md) instead for very large textures.  
  
You can't use `GetPixel` with textures that use Crunch texture compression. Use [GetPixels32](Texture2DArray.GetPixels32.md) instead.

```csharp
using UnityEngine;

public class Texture2DArrayExample : MonoBehaviour
{
    public Texture2DArray source;
    public Texture2DArray destination;

    void Start()
    {
        // Get a copy of the color data from the source Texture2DArray, in high-precision float format.
        // Each element in the array represents the color data for an individual pixel.
        int sourceSlice = 0;
        int sourceMipLevel = 0;
        Color[] pixels = source.GetPixels(sourceSlice, sourceMipLevel);

        // If required, manipulate the pixels before applying them to the destination Texture2DArray.
        // This example code reverses the array, which rotates the image 180 degrees.
        System.Array.Reverse(pixels, 0, pixels.Length);

        // Set the pixels of the destination Texture2DArray.
        int destinationSlice = 0;
        int destinationMipLevel = 0;
        destination.SetPixels(pixels, destinationSlice, destinationMipLevel);

        // Apply changes to the destination Texture2DArray, which uploads its data to the GPU.
        destination.Apply();
    }
}
```

Additional resources: [GetPixels32](Texture2DArray.GetPixels32.md), [GetPixelData](Texture2DArray.GetPixelData.md), [SetPixels](Texture2DArray.SetPixels.md), [Graphics.CopyTexture](Graphics.CopyTexture.md).
