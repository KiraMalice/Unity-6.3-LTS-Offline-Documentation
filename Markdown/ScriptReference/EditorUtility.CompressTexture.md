---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorUtility.CompressTexture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorUtility.CompressTexture.html"
source_sha256: 828831c5e9937b9c86c0e9272945aa8d5ef110970ea2ffa69130b06af630c6b4
---

# [EditorUtility](EditorUtility.md).CompressTexture

## Declaration

```csharp
public static void CompressTexture(Texture2D texture,
TextureFormat format,
int quality);
```

## Declaration

```csharp
public static void CompressTexture(Texture2D texture,
TextureFormat format,
TextureCompressionQuality quality);
```

### Description

Compress a texture.

Use this function to explicitly compress a texture into specified format.  
  
Unity does not support the compression of textures into signed EAC formats.
Additionally, only the following formats are supported if the texture to compress uses non-power of two (NPOT) dimensions and has a mipmap:

- Crunch formats
- BC4
- BC5
- ASTC formats

The texture is left unchanged if Unity is unable to compress it.  
  
If you want to do texture compression in-game, use [Texture2D.Compress](Texture2D.Compress.md) function, which
will use faster but lower quality DXT1/DXT5 (also known as BC1/BC3) or ETC/EAC compression.

```csharp
using UnityEngine;
using UnityEditor;

public class CompressTextureExample : AssetPostprocessor
{
    // Automatically Compress all imported textures to the project to RGB24
    void OnPostprocessTexture(Texture2D t)
    {
        EditorUtility.CompressTexture(t, TextureFormat.RGB24, TextureCompressionQuality.Normal);
    }
}
```
