---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextureImporter-mipmapLimitGroupName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextureImporter-mipmapLimitGroupName.html"
source_sha256: 5ba9e1aba14dadb36a02731db781483cb2754a59496d6a9789c34c411abb037e
---

# [TextureImporter](TextureImporter.md).mipmapLimitGroupName

[Switch to Manual](../Manual/class-TextureImporter.md "Go to TextureImporter Component in the Manual")

## Declaration

```csharp
public string mipmapLimitGroupName;
```

### Description

Name of the texture mipmap limit group to which this texture belongs.

Has no effect if the [textureShape](TextureImporter-textureShape.md) is not `Texture2D` or `Texture2DArray`. Also, has no effect on textures without mipmaps. For additional information, see [Texture2D.mipmapLimitGroup](Texture2D-mipmapLimitGroup.md) and [Texture2DArray.mipmapLimitGroup](Texture2DArray-mipmapLimitGroup.md).  
  
Additional resources: [TextureMipmapLimitGroups](TextureMipmapLimitGroups.md).
