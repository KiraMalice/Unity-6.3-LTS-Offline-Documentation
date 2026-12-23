---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Texture2DArray-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Texture2DArray-ctor.html"
source_sha256: d7e19376954365dd040cc6f82e2e86f85522e67d62a4b4724d2516a7efd91067
---

# Texture2DArray Constructor

[Switch to Manual](../Manual/class-Texture2DArray.md "Go to Texture2DArray Component in the Manual")

## Declaration

```csharp
public Texture2DArray(int width,
int height,
int depth,
TextureFormat textureFormat,
bool mipChain,
bool linear = false);
```

## Declaration

```csharp
public Texture2DArray(int width,
int height,
int depth,
TextureFormat textureFormat,
bool mipChain,
bool linear = false,
bool createUninitialized = false);
```

## Declaration

```csharp
public Texture2DArray(int width,
int height,
int depth,
TextureFormat textureFormat,
int mipCount,
bool linear);
```

## Declaration

```csharp
public Texture2DArray(int width,
int height,
int depth,
TextureFormat textureFormat,
int mipCount,
bool linear,
bool createUninitialized);
```

## Declaration

```csharp
public Texture2DArray(int width,
int height,
int depth,
TextureFormat textureFormat,
int mipCount,
bool linear,
bool createUninitialized,
MipmapLimitDescriptor mipmapLimitDescriptor);
```

### Parameters

| Parameter | Description |
| --- | --- |
| width | Width of texture array in pixels. |
| height | Height of texture array in pixels. |
| depth | Number of elements in the texture array. |
| linear | Does the texture contain non-color data (i.e. don't do any color space conversions when sampling)? Default is false. |
| textureFormat | Format of the texture. |
| mipChain | Should mipmaps be created? |
| mipCount | Amount of mips to allocate for the texture array. |
| createUninitialized | Use this flag to create the texture with uninitialized data. When overriding all texels anyway, this can lead to improved performance and reduced memory usage. |
| mipmapLimitDescriptor | Determines whether the texture uses a mipmap limit, and which mipmap limit to use. See [MipmapLimitDescriptor](MipmapLimitDescriptor.md) |

### Description

Create a new texture array.

Enable `createUninitialized` to make the texture reference uninitialized data (both on the CPU and GPU). When overriding all texels, this can lead to improved performance and reduced memory usage during construction. Note that sampling an uninitialized texture gives unpredictable values.  
  
Usually you will want to set the colors of the texture after creating it.
Use [SetPixels](Texture2DArray.SetPixels.md), [SetPixels32](Texture2DArray.SetPixels32.md) or [Graphics.CopyTexture](Graphics.CopyTexture.md) functions for that.  
  
Note that this class does not support Texture2DArray creation with a Crunch compression [TextureFormat](TextureFormat.md).  
  
When you enable mipmap limits with a `mipmapLimitDescriptor`, a readable CPU copy is required for the texture to reupload when quality settings change. If the texture is made nonreadable (see [Texture2DArray.Apply](Texture2DArray.Apply.md)), the uploaded resolution will no longer adapt to the active quality level.
