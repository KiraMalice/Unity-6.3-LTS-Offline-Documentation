---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextureImporter-isReadable.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextureImporter-isReadable.html"
source_sha256: 65d47a8342907bfea164ea72cfeffb9b849f1f82d5ea27d98ee76d1d196766e2
---

# [TextureImporter](TextureImporter.md).isReadable

[Switch to Manual](../Manual/class-TextureImporter.md "Go to TextureImporter Component in the Manual")

## Declaration

```csharp
public bool isReadable;
```

### Description

Whether Unity stores an additional copy of the imported texture's pixel data in CPU-addressable memory.

By default, this is `false`. Set this to `true` only if you want to use the texture with methods that read, write, and manipulate the pixel data on the CPU, such as [Texture2D.GetPixels](Texture2D.GetPixels.md) or [ImageConversion.EncodeToPNG](ImageConversion.EncodeToPNG.md).  
  
 For more information, see [Texture.isReadable](Texture-isReadable.md).  
  
 This corresponds to the **Read/Write Enabled** setting in the [Texture Import Settings](../Manual/class-TextureImporter.md).
