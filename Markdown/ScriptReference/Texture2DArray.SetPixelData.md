---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Texture2DArray.SetPixelData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Texture2DArray.SetPixelData.html"
source_sha256: 1280146d19d9f92a9667557f05109aa9524315685e7759e8e37e89863b7322c3
---

# [Texture2DArray](Texture2DArray.md).SetPixelData

[Switch to Manual](../Manual/class-Texture2DArray.md "Go to Texture2DArray Component in the Manual")

## Declaration

```csharp
public void SetPixelData(T[] data,
int mipLevel,
int element,
int sourceDataStartIndex = 0);
```

## Declaration

```csharp
public void SetPixelData(NativeArray<T> data,
int mipLevel,
int element,
int sourceDataStartIndex = 0);
```

### Parameters

| Parameter | Description |
| --- | --- |
| data | The array of data to use. |
| mipLevel | The mipmap level to write to. The range is `0` through the texture's [Texture.mipmapCount](Texture-mipmapCount.md). The default value is `0`. |
| element | The array slice to copy pixels to. |
| sourceDataStartIndex | The index in the source array to start copying from. The default value is `0`. |

### Description

Sets the raw data of an entire mipmap level directly in CPU memory.

This method sets pixel data for the texture in CPU memory. [Texture.isReadable](Texture-isReadable.md) must be `true`, and you must call [Apply](Texture2DArray.Apply.md) after `SetPixelData` to upload the changed pixels to the GPU.  
  
`SetPixelData` is useful if you want to load compressed or other non-color texture format data into a texture.  
  
The size of the `data` array must be the width × height of the mipmap level, and the data layout must match the texture format, otherwise `SetPixelData` fails. You can use `byte` for `T` if you don't want to define a custom struct to match the texture format.  
  
Unity throws an exception when `SetPixelData` fails.  
  
Additional resources: [SetPixels](Texture2DArray.SetPixels.md), [GetPixelData](Texture2DArray.GetPixelData.md), [Apply](Texture2DArray.Apply.md).

```csharp
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    public Texture2DArray texture;
    public void Start()
    {
        texture = new Texture2DArray(2, 2, 3, TextureFormat.RGB24, true);
        var data = new byte[]
        {
            // mip 0: 2x2 size
            255, 0, 0, // red
            0, 255, 0, // green
            0, 0, 255, // blue
            255, 235, 4, // yellow
            // mip 1: 1x1 size
            0, 255, 255 // cyan
        };
        texture.SetPixelData(data, 0, 0, 0); // mip 0
        texture.SetPixelData(data, 1, 0, 12); // mip 1
        texture.filterMode = FilterMode.Point;
        texture.Apply(updateMipmaps: false);
    }
}
```
