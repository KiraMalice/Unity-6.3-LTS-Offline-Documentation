---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/U2D.SpriteAtlasAsset.SetIncludeInBuild.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/U2D.SpriteAtlasAsset.SetIncludeInBuild.html"
source_sha256: 05aaa02e327bb536f7e14eb34c9313376b701bf70556eacf41f6d82ac0fb875c
---

**Method group is Obsolete**

# [SpriteAtlasAsset](U2D.SpriteAtlasAsset.md).SetIncludeInBuild

## Declaration

```csharp
Obsolete 


public void SetIncludeInBuild(bool value);
```

### Description

Defines if the [SpriteAtlas](U2D.SpriteAtlas.md)'s packed Textures that the Importer generates are included in the build with the [Sprite](Sprite.md) after packing is done.

Include this to ensure that the Sprite refers to the Atlas's packed Textures at run time.If the method is not included, then the packed Texture is not included in the build. The Texture can be late bound to the Sprite at run time.
