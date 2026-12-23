---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Texture2DArray-mipmapLimitGroup.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Texture2DArray-mipmapLimitGroup.html"
source_sha256: d0c11dd1b7231f7455c3138d05dcb8b4dbbceb26559d8f0515a359f0a6433cf0
---

# [Texture2DArray](Texture2DArray.md).mipmapLimitGroup

[Switch to Manual](../Manual/class-Texture2DArray.md "Go to Texture2DArray Component in the Manual")

## Declaration

```csharp
public string mipmapLimitGroup;
```

### Description

The name of the texture mipmap limit group that this texture is associated with. (Read Only)

If this texture has a mipmap limit group assignment, this texture respects the [TextureMipmapLimitSettings](TextureMipmapLimitSettings.md) of that group.
If this texture does not have a group assignment, or the indicated group does not exist, this texture takes the [QualitySettings.globalTextureMipmapLimit](QualitySettings-globalTextureMipmapLimit.md) instead.
If you construct or import this texture, assign it to a mipmap limit group that does not yet exist, then create that mipmap limit group, this texture respects the [TextureMipmapLimitSettings](TextureMipmapLimitSettings.md) of that new group.  
  
Set this property in the constructor or in the texture importer, because you cannot set this property after creating the texture.
If the texture has no mipmaps, this property has no effect.  
  
Additional resources: [TextureMipmapLimitGroups](TextureMipmapLimitGroups.md), [TextureImporter.mipmapLimitGroupName](TextureImporter-mipmapLimitGroupName.md).
