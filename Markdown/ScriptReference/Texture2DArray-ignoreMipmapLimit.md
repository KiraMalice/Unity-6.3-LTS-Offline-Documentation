---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Texture2DArray-ignoreMipmapLimit.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Texture2DArray-ignoreMipmapLimit.html"
source_sha256: 79e784164b4a4e98e8a0bcc4a60b93f42282ee9ce13d5b68816d05f1adced683
---

# [Texture2DArray](Texture2DArray.md).ignoreMipmapLimit

[Switch to Manual](../Manual/class-Texture2DArray.md "Go to Texture2DArray Component in the Manual")

## Declaration

```csharp
public bool ignoreMipmapLimit;
```

### Description

This property causes a texture to ignore all texture mipmap limit settings.

When this property is `true`, Unity always uploads the texture to the GPU at full resolution, disregarding the active quality setting's global texture mipmap limit and texture mipmap limit group settings, even if this texture has a texture mipmap limit group set.  
  
When this property is `false`, the texture respects the active quality setting's global texture mipmap limit, unless the texture is part of a [mipmapLimitGroup](Texture2DArray-mipmapLimitGroup.md).  
  
When changing this property at runtime: if this causes the actual mipmap limit for this texture to change, then the texture will be reuploaded to the GPU.
For an optimal workflow, set this property in the constructor or in the texture importer to immediately upload the texture with the currently active mipmap limits properly applied or ignored.
If the texture has no mipmaps, this property has no effect. Note that this can only be toggled at runtime if the Texture is [readable](Texture-isReadable.md).
By default, this property is set to `true` when created in a script, which means all mipmap levels are uploaded.  
  
Additional resources: [TextureImporter.ignoreMipmapLimit](TextureImporter-ignoreMipmapLimit.md), [MipmapLimitDescriptor](MipmapLimitDescriptor.md), [QualitySettings.globalTextureMipmapLimit](QualitySettings-globalTextureMipmapLimit.md).
