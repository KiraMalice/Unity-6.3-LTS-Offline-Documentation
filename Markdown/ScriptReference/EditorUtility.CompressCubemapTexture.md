---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorUtility.CompressCubemapTexture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorUtility.CompressCubemapTexture.html"
source_sha256: c8fe2b8ab8341b5130357d9cd7ce71b47108a464512a6f347365f590092742cc
---

# [EditorUtility](EditorUtility.md).CompressCubemapTexture

## Declaration

```csharp
public static void CompressCubemapTexture(Cubemap texture,
TextureFormat format,
int quality);
```

## Declaration

```csharp
public static void CompressCubemapTexture(Cubemap texture,
TextureFormat format,
TextureCompressionQuality quality);
```

### Description

Compress a cubemap texture.

Use this method to explicitly compress a cubemap texture into the specified format.  
  
Unity does not support the compression of textures into signed EAC formats.
Additionally, only the following formats are supported if the texture to compress uses non-power of two (NPOT) dimensions and has a mipmap:

- Crunch formats
- BC4
- BC5
- ASTC formats

The texture is left unchanged if Unity is unable to compress it.

```csharp
using UnityEngine;
using UnityEditor;

public class CompressCubemapTextureExample : AssetPostprocessor
{
    // Automatically Compress all imported cube map textures to the project to RGB24
    void OnPostprocessTexture(Cubemap t)
    {
        EditorUtility.CompressCubemapTexture(t, TextureFormat.RGB24, TextureCompressionQuality.Normal);
    }
}
```
