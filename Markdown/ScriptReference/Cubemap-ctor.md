---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Cubemap-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Cubemap-ctor.html"
source_sha256: 447317a7274bd33b5603a5587e5bc1c075faf88daf2240d93a7b06d6d8ee111f
---

# Cubemap Constructor

## Declaration

```csharp
public Cubemap(int width,
TextureFormat textureFormat,
bool mipChain);
```

## Declaration

```csharp
public Cubemap(int width,
TextureFormat textureFormat,
bool mipChain,
bool createUninitialized = false);
```

## Declaration

```csharp
public Cubemap(int width,
TextureFormat format,
int mipCount);
```

## Declaration

```csharp
public Cubemap(int width,
TextureFormat format,
int mipCount,
bool createUninitialized = false);
```

### Parameters

| Parameter | Description |
| --- | --- |
| format | Pixel data format to be used for the Cubemap. |
| width | Width/height of a cube face in pixels. |
| textureFormat | Pixel data format to be used for the Cubemap. |
| mipChain | Should mipmaps be created? |
| createUninitialized | Use this flag to create the texture with uninitialized data. When overriding all texels anyway, this can lead to improved performance and reduced memory usage. |
| mipCount | Number of mipmaps to be created. Use TextureCreationFlags.MipChain to generate a full mipchain. |

### Description

Create a new empty cubemap texture.

The texture will be `size` on each side and can be created with or without mipmaps.  
  
Enable `createUninitialized` to make the texture reference uninitialized data (both on the CPU and GPU). When overriding all texels, this can lead to improved performance and reduced memory usage during construction. Note that sampling an uninitialized texture gives unpredictable values.  
  
Usually you will want to set the colors of the texture after creating it, using
[SetPixel](Cubemap.SetPixel.md) and [Apply](Cubemap.Apply.md) functions.  
  
Note that this class does not support Cubemap creation from a script with a Crunch compression [TextureFormat](TextureFormat.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    public Cubemap texture;

    void Start()
    {
        // Create a new Cubemap texture.
        texture = new Cubemap(128, TextureFormat.RGBA32, false);
    }
}
```

Additional resources: [SetPixel](Cubemap.SetPixel.md), [Apply](Cubemap.Apply.md) functions.
