---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Texture3D-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Texture3D-ctor.html"
source_sha256: 8b3e7a8aa1d693d245d385d6cda7a4c3dc522b11cb0c06979d46ed461f769bf9
---

# Texture3D Constructor

[Switch to Manual](../Manual/class-Texture3D.md "Go to Texture3D Component in the Manual")

## Declaration

```csharp
public Texture3D(int width,
int height,
int depth,
TextureFormat textureFormat,
bool mipChain,
bool createUninitialized = false);
```

## Declaration

```csharp
public Texture3D(int width,
int height,
int depth,
TextureFormat textureFormat,
bool mipChain,
IntPtr nativeTex = IntPtr.Zero);
```

## Declaration

```csharp
public Texture3D(int width,
int height,
int depth,
TextureFormat textureFormat,
int mipCount,
IntPtr nativeTex = IntPtr.Zero);
```

## Declaration

```csharp
public Texture3D(int width,
int height,
int depth,
TextureFormat textureFormat,
int mipCount,
IntPtr nativeTex = IntPtr.Zero,
bool createUninitialized = false);
```

### Parameters

| Parameter | Description |
| --- | --- |
| width | Width of texture in pixels. |
| height | Height of texture in pixels. |
| depth | Depth of texture in pixels. |
| textureFormat | Texture data format. |
| mipChain | Determines whether the texture has mipmaps or not. A value of 1 (true) means the texture does have mipmaps, and a value of 0 (false) means the texture doesn't have mipmaps. |
| nativeTex | External native texture pointer to use. Defaults to generating its own internal native texture. |
| mipCount | Amount of mipmaps to allocate for the texture. |
| createUninitialized | Use this flag to create the texture with uninitialized data. When overriding all texels anyway, this can lead to improved performance and reduced memory usage. |

### Description

Create a new empty 3D Texture.

3D textures can be thought of as a box of pixels, with width, height and depth. Note that large textures can consume a lot of memory, for example a 1024x512x256 texture with [TextureFormat.ARGB32](TextureFormat.ARGB32.md) format and no mipmaps will consume 512MB of memory.  
  
Note that this class does not support Texture3D creation with a Crunch compression [TextureFormat](TextureFormat.md).  
  
Enable `createUninitialized` to make the texture reference uninitialized data (both on the CPU and GPU). When overriding all texels, this can lead to improved performance and reduced memory usage during construction. Note that sampling an uninitialized texture gives unpredictable values.  
  
Additional resources: [SetPixel](Texture3D.SetPixel.md), [SetPixels](Texture3D.SetPixels.md), [SetPixels32](Texture3D.SetPixels32.md), [Apply](Texture3D.Apply.md) functions.
