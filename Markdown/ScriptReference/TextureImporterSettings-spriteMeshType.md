---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextureImporterSettings-spriteMeshType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextureImporterSettings-spriteMeshType.html"
source_sha256: 0e9f4cc77df592a504d1711bfe771cb28efe27fa7f3f27a1987811816b511a5b
---

# [TextureImporterSettings](TextureImporterSettings.md).spriteMeshType

## Declaration

```csharp
public SpriteMeshType spriteMeshType;
```

### Description

[SpriteMeshType](SpriteMeshType.md) defines the type of Mesh that [TextureImporter](TextureImporter.md) generates for a Sprite.

When [SpriteMeshType.FullRect](SpriteMeshType.FullRect.md) is specified, it will generate a rectangle Mesh equal to the user specified Sprite size.  
  
When [SpriteMeshType.Tight](SpriteMeshType.Tight.md) is specified, it will generate a tight Mesh based on pixel alpha values.
