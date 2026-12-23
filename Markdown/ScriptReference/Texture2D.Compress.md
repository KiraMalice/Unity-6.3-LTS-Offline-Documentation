---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Texture2D.Compress.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Texture2D.Compress.html"
source_sha256: 8903bc4e7d865025c0cc3d87f7fcf698616963d25abab6784a1922279e15be2c
---

# [Texture2D](Texture2D.md).Compress

## Declaration

```csharp
public void Compress(bool highQuality);
```

### Description

Compress texture at runtime to DXT/BCn or ETC formats.

Use this to compress textures at runtime. Compressed textures use less graphics memory and are faster to render. For more information on texture compression, see [Texture compression](../Manual/texture-compression-formats.md).  
  
The format that Unity compresses the texture to depends on the platform, and the properties of the texture.  
  
 texture will be in [TextureFormat.DXT1](TextureFormat.DXT1.md) (BC1) format if the original texture
had no alpha channel, and in [TextureFormat.DXT5](TextureFormat.DXT5.md) (BC3) format if it had alpha channel.
If the original texture was [TextureFormat.R8](TextureFormat.R8.md), the compressed format will be [TextureFormat.BC4](TextureFormat.BC4.md).
If the original texture was [TextureFormat.RG16](TextureFormat.RG16.md), the compressed format will be [TextureFormat.BC5](TextureFormat.BC5.md).  
  
On Android, iOS and tvOS, this will compress the texture to the ETC/EAC family of formats.  
  
Passing `true` for `highQuality` parameter will dither the source texture during compression,
which helps to reduce compression artifacts but is slightly slower. This parameter is ignored for ETC compression.  
  
If the graphics card does not support compression or the texture is already in compressed format,
then Compress does nothing.  
  
In the Editor scripts, you probably want to use [EditorUtility.CompressTexture](EditorUtility.CompressTexture.md), which
compresses using slower, but higher quality compression. It can also compress into other compressed formats.  
  
You can also load already precompressed data into a texture using [LoadRawTextureData](Texture2D.LoadRawTextureData.md) function.  
  
Additional resources: [SetPixels](Texture2D.SetPixels.md), [EditorUtility.CompressTexture](EditorUtility.CompressTexture.md), [LoadRawTextureData](Texture2D.LoadRawTextureData.md).
