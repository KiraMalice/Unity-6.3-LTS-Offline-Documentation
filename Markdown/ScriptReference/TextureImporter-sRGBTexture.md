---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextureImporter-sRGBTexture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextureImporter-sRGBTexture.html"
source_sha256: b0a77aac99a3688290104a9b079c046ffa946d9bfffcbac63043b9a91a280d70
---

# [TextureImporter](TextureImporter.md).sRGBTexture

[Switch to Manual](../Manual/class-TextureImporter.md "Go to TextureImporter Component in the Manual")

## Declaration

```csharp
public bool sRGBTexture;
```

### Description

Whether this texture stores data in sRGB (also called gamma) color space.

This setting is only relevant when your project uses [Linear color space](../Manual/LinearLighting.md). It determines whether the GPU converts data from sRGB color space to linear color space when it samples the texture in a shader.  
  
Non-HDR textures that contain color data typically store their data as sRGB values. This data requires conversion, so this value should be `true`.  
  
HDR textures and textures that store data other than color (for example, normal maps) typically store their data as linear values. This data does not require conversion, so this value should be `false`. This value should also be `false` for legacy IMGUI textures.  
  
Unity marks various textures that typically store linear data (normal maps, other non-color textures, and HDR data) as "linear" by default.  
  
This flag corresponds to "sRGB (Color Texture)" option in [class-TextureImporter](../Manual/class-TextureImporter.md).  
  
Additional resources: [Color space](../Manual/LinearLighting.md), [PlayerSettings.colorSpace](PlayerSettings-colorSpace.md).
