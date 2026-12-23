---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Texture2D-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Texture2D-ctor.html"
source_sha256: 950e92243fb326f827579a91f471a85fe461363eafecc5647c1d10afd98b24fe
---

# Texture2D Constructor

## Declaration

```csharp
public Texture2D(int width,
int height);
```

### Parameters

| Parameter | Description |
| --- | --- |
| width | The width in pixels of the texture being created. Should be greater than 0. |
| height | The height in pixels of the texture being created. Should be greater than 0. |

### Description

Create a new empty texture.

The texture will be `width` by `height` size, with an RGBA32 [TextureFormat](TextureFormat.md), with mipmaps and in sRGB color space.  
  
Usually you will want to set the colors of the texture after creating it, using
[SetPixel](Texture2D.SetPixel.md), [SetPixels](Texture2D.SetPixels.md) and [Apply](Texture2D.Apply.md) functions.

```csharp
// Create a new texture and assign it to the renderer's material
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        Texture2D texture = new Texture2D(128, 128);
        Renderer renderer = GetComponent<Renderer>();
        renderer.material.mainTexture = texture;
    }
}
```

Additional resources: [SetPixel](Texture2D.SetPixel.md), [SetPixels](Texture2D.SetPixels.md), [Apply](Texture2D.Apply.md) functions.

---

## Declaration

```csharp
public Texture2D(int width,
int height,
TextureFormat textureFormat,
bool mipChain);
```

### Parameters

| Parameter | Description |
| --- | --- |
| width | The width in pixels of the texture being created. Should be greater than 0. |
| height | The height in pixels of the texture being created. Should be greater than 0. |
| textureFormat | The format of the texture being created. |
| mipChain | Whether you want to generate mipmaps for the texture being created. Mipmaps reduce texture aliasing, but do take up some extra GPU memory. |

### Description

Create a new empty texture.

The texture will be `width` by `height` size, with a given `format`, with mipmaps or without.  
  
Usually you will want to set the colors of the texture after creating it, using
[SetPixel](Texture2D.SetPixel.md), [SetPixels](Texture2D.SetPixels.md) and [Apply](Texture2D.Apply.md) functions.  
  
Additional resources: [SetPixel](Texture2D.SetPixel.md), [SetPixels](Texture2D.SetPixels.md), [Apply](Texture2D.Apply.md) functions.

---

## Declaration

```csharp
public Texture2D(int width,
int height,
TextureFormat textureFormat = TextureFormat.RGBA32,
int mipCount = -1,
bool linear = false);
```

## Declaration

```csharp
public Texture2D(int width,
int height,
TextureFormat textureFormat = TextureFormat.RGBA32,
bool mipChain = true,
bool linear = false);
```

### Parameters

| Parameter | Description |
| --- | --- |
| width | The width in pixels of the texture being created. Should be greater than 0. |
| height | The height in pixels of the texture being created. Should be greater than 0. |
| textureFormat | The format of the texture being created. |
| mipCount | The number of mipmaps for the texture being created. If this is less than or equal to zero, the number of mipmaps is automatically calculated based on the dimensions of the texture. If this is one, no mipmaps are generated for the texture. If this is greater than one, then this is the number of mipmaps generated. Mipmaps reduce texture aliasing but do take up some extra GPU memory. |
| linear | If true, the texture being created is in linear space. If false, it is in sRGB space. Linear space should be used for textures where you care about the raw values, i.e. where you won't apply gamma correction. These are textures like normal maps, roughness maps, displacement maps, etc. sRGB space should be used for textures that contain colors that are meant for human eyes. Examples include diffuse maps, and emissive maps. |
| mipChain | Whether you want to generate mipmaps for the texture being created. Mipmaps reduce texture aliasing, but do take up some extra GPU memory. |

### Description

Create a new empty texture.

The texture will be `width` by `height` size, with a given `format`, with mipmaps
or without, and in either the linear color space or the sRGB color space.  
  
Usually you will want to set the colors of the texture after creating it, using
[SetPixel](Texture2D.SetPixel.md), [SetPixels](Texture2D.SetPixels.md) and [Apply](Texture2D.Apply.md) functions.  
  
Additional resources: [SetPixel](Texture2D.SetPixel.md), [SetPixels](Texture2D.SetPixels.md), [Apply](Texture2D.Apply.md) functions.

---

## Declaration

```csharp
public Texture2D(int width,
int height,
TextureFormat textureFormat = TextureFormat.RGBA32,
int mipCount = -1,
bool linear = false,
bool createUninitialized = false);
```

## Declaration

```csharp
public Texture2D(int width,
int height,
TextureFormat textureFormat = TextureFormat.RGBA32,
bool mipChain = true,
bool linear = false,
bool createUninitialized = false);
```

### Parameters

| Parameter | Description |
| --- | --- |
| width | The width in pixels of the texture being created. Should be greater than 0. |
| height | The height in pixels of the texture being created. Should be greater than 0. |
| textureFormat | The format of the texture being created. |
| mipCount | The number of mipmaps for the texture being created. If this is less than or equal to zero, the number of mipmaps is automatically calculated based on the dimensions of the texture. If this is one, no mipmaps are generated for the texture. If this is greater than one, then this is the number of mipmaps generated. Mipmaps reduce texture aliasing but do take up some extra GPU memory. |
| linear | If true, the texture being created is in linear space. If false, it is in sRGB space. Linear space should be used for textures where you care about the raw values, i.e. where you won't apply gamma correction. These are textures like normal maps, roughness maps, displacement maps, etc. sRGB space should be used for textures that contain colors meant for human eyes. Examples include diffuse maps and emissive maps. |
| createUninitialized | Enable `createUninitialized` to make the texture reference uninitialized data (both on the CPU and GPU). Initializing data comes at a small cost. If you're going to overwrite all texels without reading them first, you can set this to true, to potentially get improved performance and reduced memory usage during construction. Note that sampling an uninitialized texture gives unpredictable values. |
| mipChain | Whether you want to generate mipmaps for the texture being created. Mipmaps reduce texture aliasing, but do take up some extra GPU memory. |

### Description

Create a new empty texture.

The texture will be `width` by `height` size, with a given `format`, with mipmaps
or without, and in either the linear color space or the sRGB color space.  
  
Usually you will want to set the colors of the texture after creating it, using
[SetPixel](Texture2D.SetPixel.md), [SetPixels](Texture2D.SetPixels.md) and [Apply](Texture2D.Apply.md) functions.  
  
Additional resources: [SetPixel](Texture2D.SetPixel.md), [SetPixels](Texture2D.SetPixels.md), [Apply](Texture2D.Apply.md) functions.

---

## Declaration

```csharp
public Texture2D(int width,
int height,
TextureFormat textureFormat = TextureFormat.RGBA32,
int mipCount = -1,
bool linear = false,
bool createUninitialized = false,
MipmapLimitDescriptor mipmapLimitDescriptor);
```

### Parameters

| Parameter | Description |
| --- | --- |
| width | The width in pixels of the texture being created. Should be greater than 0. |
| height | The height in pixels of the texture being created. Should be greater than 0. |
| textureFormat | The format of the texture being created. |
| mipCount | The number of mipmaps for the texture being created. If this is less than or equal to zero, the number of mipmaps is automatically calculated based on the dimensions of the texture. If this is one, no mipmaps are generated for the texture. If this is greater than one, then this is the number of mipmaps generated. Mipmaps reduce texture aliasing but do take up some extra GPU memory. |
| linear | If true, the texture being created is in linear space. If false, it is in sRGB space. Linear space should be used for textures where you care about the raw values, i.e. where you won't apply gamma correction. These are textures like normal maps, roughness maps, displacement maps, etc. sRGB space should be used for textures that contain colors meant for human eyes. Examples include diffuse maps and emissive maps. |
| createUninitialized | Enable `createUninitialized` to make the texture reference uninitialized data (both on the CPU and GPU). Initializing data comes at a small cost. If you're going to overwrite all texels without reading them first, you can set this to true, to potentially get improved performance and reduced memory usage during construction. Note that sampling an uninitialized texture gives unpredictable values. |
| mipmapLimitDescriptor | Use a [MipmapLimitDescriptor](MipmapLimitDescriptor.md) to make the texture use the global mipmap limit from the current Quality Settings, or the mipmap limit of a [TextureMipmapLimitGroup](TextureMipmapLimitGroups.md). Note that a readable CPU copy is required for the texture to re-upload when quality settings change. If the texture is made nonreadable (see [Texture2D.Apply](Texture2D.Apply.md)), the uploaded resolution will no longer adapt to the active quality level. |

### Description

Create a new empty texture.

The texture will be `width` by `height` size, with a given `format`, with mipmaps
or without, and in either the linear color space or the sRGB color space.  
  
Usually you will want to set the colors of the texture after creating it, using
[SetPixel](Texture2D.SetPixel.md), [SetPixels](Texture2D.SetPixels.md) and [Apply](Texture2D.Apply.md) functions.  
  
Additional resources: [SetPixel](Texture2D.SetPixel.md), [SetPixels](Texture2D.SetPixels.md), [Apply](Texture2D.Apply.md) functions.
