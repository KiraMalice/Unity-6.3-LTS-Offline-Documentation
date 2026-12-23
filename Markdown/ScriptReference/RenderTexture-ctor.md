---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderTexture-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderTexture-ctor.html"
source_sha256: aa477174c71b4d9bb571db29265646faa5cdd5d0e83014002926b82a17c4d596
---

# [RenderTexture](RenderTexture.md).RenderTexture Constructor

[Switch to Manual](../Manual/class-RenderTexture.md "Go to RenderTexture Component in the Manual")

## Declaration

```csharp
public RenderTexture(RenderTexture textureToCopy);
```

## Declaration

```csharp
public RenderTexture(RenderTextureDescriptor desc);
```

## Declaration

```csharp
public RenderTexture(int width,
int height,
int depth,
RenderTextureFormat format = RenderTextureFormat.Default,
RenderTextureReadWrite readWrite = RenderTextureReadWrite.Default);
```

## Declaration

```csharp

```

## Declaration

```csharp

```

## Declaration

```csharp

```

## Declaration

```csharp

```

## Declaration

```csharp

```

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| width | Texture width in pixels. |
| height | Texture height in pixels. |
| depth | Number of bits in depth buffer (0, 16, 24 or 32). Note that only 24 and 32 bit depth have stencil buffer support. |
| format | Texture color format. |
| colorFormat | The color format for the RenderTexture. |
| depthStencilFormat | The depth stencil format for the RenderTexture. |
| mipCount | Amount of mips to allocate for the RenderTexture. |
| readWrite | How color space conversions are applied on texture read/write. |
| desc | Create the RenderTexture with the settings in the RenderTextureDescriptor. |
| textureToCopy | Copy the settings from another RenderTexture. |

### Description

Creates a new RenderTexture object.

The render texture is created with `width` by `height` size, with a depth buffer
of `depth` bits (depth can be 0, 16, 24 or 32), and in `format` format and with sRGB read / write on or off.  
  
Note that constructing a RenderTexture object does not create the hardware representation immediately.
The actual render texture is created upon first use or when [Create](RenderTexture.Create.md) is called manually. So after
constructing the render texture, it is possible to set additional variables, like [format](RenderTexture-graphicsFormat.md),
[dimension](RenderTexture-dimension.md) and so on.  
  
Also note that your graphics device capabilities determine the maximum size of a RenderTexture. To determine the maximum size, use [SystemInfo.maxTextureSize](SystemInfo-maxTextureSize.md) for 2D and cubemap RenderTextures, [SystemInfo.maxTexture3DSize](SystemInfo-maxTexture3DSize.md) for 3D RenderTextures, and [SystemInfo.maxTextureSize](SystemInfo-maxTextureSize.md) and [SystemInfo.maxTextureArraySlices](SystemInfo-maxTextureArraySlices.md) for 2D array RenderTextures.  
  
When the requested size exceeds the maximum size, Unity's behavior varies. If the RenderTexture is not a 3D texture, and the requested size is a power of two, Unity automatically scales down the requested size by a factor of 2 until it is below the maximum, and then creates the RenderTexture at that size. Otherwise, Unity fails to create the RenderTexture, and throws an error.  
  
Additional resources: [format](RenderTexture-graphicsFormat.md), [GetTemporary](RenderTexture.GetTemporary.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    public RenderTexture rt;

    void  Start()
    {
        rt = new RenderTexture(256, 256, 16, RenderTextureFormat.ARGB32);
    }
}
```
