---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Texture-isReadable.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Texture-isReadable.html"
source_sha256: 67feec81586c0d5f6fcd17d313362566c022ac5c985130a3463f7fb0532e9b6d
---

# [Texture](Texture.md).isReadable

## Declaration

```csharp
public bool isReadable;
```

### Description

Whether Unity stores an additional copy of this texture's pixel data in CPU-addressable memory.

This is required for methods that read, write, and manipulate the pixel data on the CPU, such as [Texture2D.GetPixels](Texture2D.GetPixels.md) or [ImageConversion.EncodeToPNG](ImageConversion.EncodeToPNG.md). It is not required for methods that perform all their work on the GPU, such as [Graphics.CopyTexture](Graphics.CopyTexture.md) or [Graphics.Blit](Graphics.Blit.md).  
  
 By default, this is `false` for texture assets that you import into your project. To toggle this, use the **Read/Write Enabled** setting in the [Texture Import Settings](../Manual/class-TextureImporter.md), or set [TextureImporter.isReadable](TextureImporter-isReadable.md).  
  
 By default, this is `true` when you create a texture from a script.  
  
**Note:** Readable textures use more memory than non-readable textures. You should only make a texture readable when you need to, and you should make textures non-readable when you are done working with the data on the CPU.  
  
To make a texture non-readable at runtime, call the `Apply` method for your type of texture, for example [Texture2D.Apply](Texture2D.Apply.md) or [Cubemap.Apply](Cubemap.Apply.md) and set the `makeNoLongerReadable` parameter to `true`.
