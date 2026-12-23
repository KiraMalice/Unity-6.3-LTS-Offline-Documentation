---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CubemapArray.GetPixelData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CubemapArray.GetPixelData.html"
source_sha256: f0019d6b93b93d9bce47e7e1057957712de97a5ea720c4bf4a8454cbf533b5fb
---

# [CubemapArray](CubemapArray.md).GetPixelData

[Switch to Manual](../Manual/class-CubemapArray.md "Go to CubemapArray Component in the Manual")

## Declaration

```csharp
public NativeArray<T> GetPixelData(int mipLevel,
CubemapFace face,
int element);
```

### Parameters

| Parameter | Description |
| --- | --- |
| mipLevel | The mipmap level to read from. The range is `0` through the texture's [Texture.mipmapCount](Texture-mipmapCount.md). The default value is `0`. |
| face | The [CubemapFace](CubemapFace.md) to read from. |
| element | The array slice to read from. |

### Returns

**NativeArray<T>**
A native array that points directly to the texture's data buffer in CPU memory.

### Description

Gets the raw data from a texture.

This method returns a [NativeArray<T0>](Unity.Collections.NativeArray_1.md) that points directly to the texture's data on the CPU and has the size of the mipmap level. The array doesn't contain a copy of the data, so `GetPixelData` doesn't allocate any memory.  
  
For example, if the slice is 16 × 16 pixels and RGBA32 format, and you set `mipLevel` to `1`, the method returns an array with 64 elements (8 × 8 pixels) and a size of 256 bytes if you use [Color32](Color32.md) for `T` (4 bytes per pixel). You can use the experimental [GraphicsFormatUtility.ComputeMipmapSize](Experimental.Rendering.GraphicsFormatUtility.ComputeMipmapSize.md) API to calculate the size of a mipmap level.  
  
You usually use a struct for `T` that matches the structure of a pixel in the texture, for example [Color32](Color32.md) if the texture format uses RGBA pixels in 32-bit format, such as [TextureFormat.RGBA32](TextureFormat.RGBA32.md).  
  
You can read from and write to the returned array to get and change the data directly in CPU memory. If you write to the array, you must then call the [Apply](CubemapArray.Apply.md) method to upload the texture to the GPU.  
  
Use the returned array immediately. If you store the array and use it later, it might not point to the correct memory location if the texture has been modified or updated.  
  
If you use a small type for `T` such as `byte`, `GetPixelData` may fail because the `NativeArray` would exceed the maximum length (`Int32.MaxValue`). To avoid this, use a larger type or struct.  
  
`GetPixelData` throws an exception when it fails.  
  
Additional resources: [Apply](CubemapArray.Apply.md), [SetPixels](CubemapArray.SetPixels.md), [SetPixels32](CubemapArray.SetPixels32.md), [GetPixelData](CubemapArray.GetPixelData.md).

```csharp
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    public void Start()
    {

        // Create a cubemap array
        var m_CubemapArray = new CubemapArray(16, 3, TextureFormat.RGBA32, true);

        // Use GetPixelData to get an array that points to mipmap level 1, +z face
        var mip1Face4element1 = m_CubemapArray.GetPixelData<Color32>(1, CubemapFace.PositiveZ, 1);

        // Fill pixels in mipmap level 1 with white
        for (int i = 0; i < mip1Face4element1.Length; i++)
        {
            mip1Face4element1[i] = new Color32(255, 255, 255, 255);
        }

        // Copy the texture changes to the GPU
        m_CubemapArray.Apply(false);
    }
}
```
