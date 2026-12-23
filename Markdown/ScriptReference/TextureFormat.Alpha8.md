---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextureFormat.Alpha8.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextureFormat.Alpha8.html"
source_sha256: 9d7661505dff1a40fb27bd5b8be9ef886a81ed4cce000e524bb6fea8faa3c553
---

# [TextureFormat](TextureFormat.md).Alpha8

## Declaration

```csharp

```

### Description

Alpha-only texture format, 8 bit integer.

This format only stores the alpha channel and doesn't hold any color data. It can be used by custom shaders for computing alpha independently of the other channels. Set the texture data in the same way as with other textures, for example using [Texture2D.SetPixels](Texture2D.SetPixels.md), except only the alpha component from [Color](Color.md) is used.  
  
Additional resources: [Texture2D](Texture2D.md), [texture assets](../Manual/Textures.md).
