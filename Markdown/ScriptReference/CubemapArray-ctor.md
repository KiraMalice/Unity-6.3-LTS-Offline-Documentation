---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CubemapArray-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CubemapArray-ctor.html"
source_sha256: 1399e107a52e6ac9a94e9a16b7010c7376c4ae88d055cb8e04c17efaea846ed2
---

# CubemapArray Constructor

[Switch to Manual](../Manual/class-CubemapArray.md "Go to CubemapArray Component in the Manual")

## Declaration

```csharp
public CubemapArray(int width,
int cubemapCount,
TextureFormat textureFormat,
bool mipChain);
```

## Declaration

```csharp
public CubemapArray(int width,
int cubemapCount,
TextureFormat textureFormat,
bool mipChain,
bool linear = false,
bool createUninitialized = false);
```

## Declaration

```csharp
public CubemapArray(int width,
int cubemapCount,
TextureFormat textureFormat,
int mipCount,
bool linear);
```

## Declaration

```csharp
public CubemapArray(int width,
int cubemapCount,
TextureFormat textureFormat,
int mipCount,
bool linear,
bool createUninitialized = false);
```

### Parameters

| Parameter | Description |
| --- | --- |
| cubemapCount | Number of elements in the cubemap array. |
| linear | Does the texture contain non-color data (i.e. don't do any color space conversions when sampling)? Default is false. |
| width | Width of each cubemap face. |
| textureFormat | Format of the cubemaps. |
| mipChain | Should mipmaps be generated ? |
| mipCount | Amount of mipmaps to generate. |
| createUninitialized | Use this flag to create the texture with uninitialized data. When overriding all texels anyway, this can lead to improved performance and reduced memory usage. |

### Description

Create a new cubemap array.

Enable `createUninitialized` to make the texture reference uninitialized data (both on the CPU and GPU). When overriding all texels, this can lead to improved performance and reduced memory usage during construction. Note that sampling an uninitialized texture gives unpredictable values.  
  
Usually you will want to set the colors of the cubemaps after creating it.
Use [SetPixels](CubemapArray.SetPixels.md), [SetPixels32](CubemapArray.SetPixels32.md) or [Graphics.CopyTexture](Graphics.CopyTexture.md) functions for that.  
  
Note that this class does not support CubemapArray creation with a Crunch compression [TextureFormat](TextureFormat.md).
