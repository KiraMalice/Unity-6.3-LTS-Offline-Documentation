---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Texture3D.GetPixelData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Texture3D.GetPixelData.html"
source_sha256: 079189f4e785b540a2760c7618fe4002ad466482a53888e5a18978d2488002ae
---

# [Texture3D](Texture3D.md).GetPixelData

[Switch to Manual](../Manual/class-Texture3D.md "Go to Texture3D Component in the Manual")

## Declaration

```csharp
public NativeArray<T> GetPixelData(int mipLevel);
```

### Parameters

| Parameter | Description |
| --- | --- |
| mipLevel | The mipmap level to read from. The range is `0` through the texture's [Texture.mipmapCount](Texture-mipmapCount.md). The default value is `0`. |

### Returns

**NativeArray<T>**
A native array that points directly to the texture's data buffer in CPU memory.

### Description

Gets the raw data from a texture.

This method returns a [NativeArray<T0>](Unity.Collections.NativeArray_1.md) that points directly to the texture's data on the CPU and has the size of the mipmap level. The array doesn't contain a copy of the data, so `GetPixelData` doesn't allocate any memory.  
  
For example, if the texture is 16 × 16 × 16 pixels and RGBA32 format, and you set `mipLevel` to `1`, the method returns an array with 512 elements (8 × 8 × 8 pixels) and a size of 2048 bytes if you use [Color32](Color32.md) for `T` (4 bytes per pixel). You can use the experimental [GraphicsFormatUtility.ComputeMipmapSize](Experimental.Rendering.GraphicsFormatUtility.ComputeMipmapSize.md) API to calculate the size of a mipmap level.  
  
You usually use a struct for `T` that matches the structure of a pixel in the texture, for example [Color32](Color32.md) if the texture format uses RGBA pixels in 32-bit format, such as [TextureFormat.RGBA32](TextureFormat.RGBA32.md).  
  
You can read from and write to the returned array to get and change the data directly in CPU memory. If you write to the array, you must then call the [Apply](Texture3D.Apply.md) method to upload the texture to the GPU.  
  
Use the returned array immediately. If you store the array and use it later, it might not point to the correct memory location if the texture has been modified or updated.  
  
If you use a small type for `T` such as `byte`, `GetPixelData` may fail because the `NativeArray` would exceed the maximum length (`Int32.MaxValue`). To avoid this, use a larger type or struct.  
  
`GetPixelData` throws an exception when it fails.  
  
Additional resources: [Apply](Texture3D.Apply.md), [SetPixels](Texture3D.SetPixels.md), [SetPixels32](Texture3D.SetPixels32.md), [GetPixelData](Texture3D.GetPixelData.md).

```csharp
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    public void Start()
    {
        // Create a 3D texture
        var m_Texture3D = new Texture3D(16, 16, 16, TextureFormat.RGBA32, true);

        // Use GetPixelData to get an array that points to mipmap level 1
        var mip1Data = m_Texture3D.GetPixelData<Color32>(1);

        // Fill pixels in mipmap level 1 with white
        for (int i = 0; i < mip1Data.Length; i++)
        {
            mip1Data[i] = new Color32(255, 255, 255, 255);
        }

        // Copy the texture changes to the GPU
        m_Texture3D.Apply(false);
    }
}
```
