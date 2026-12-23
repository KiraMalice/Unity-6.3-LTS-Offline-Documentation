---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextureImporterSettings-spriteTessellationDetail.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextureImporterSettings-spriteTessellationDetail.html"
source_sha256: a63223c3556a84b92233f152fc167e3b457ae7a454ab543ed6274b394b599e57
---

# [TextureImporterSettings](TextureImporterSettings.md).spriteTessellationDetail

## Declaration

```csharp
public float spriteTessellationDetail;
```

### Description

The tessellation detail to be used for generating the mesh for the associated sprite if the SpriteMode is set to `Single`. For Multiple sprites, use the SpriteEditor to specify the value per sprite.
Valid values are in the range [0-1], with higher values generating a tighter mesh. A default of -1 will allow Unity to determine the value automatically.
