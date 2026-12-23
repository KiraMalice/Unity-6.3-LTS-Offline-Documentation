---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/U2D.SpriteAtlasExtensions.SetIncludeInBuild.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/U2D.SpriteAtlasExtensions.SetIncludeInBuild.html"
source_sha256: 07fdf834cdc9c3940d0f5ece2396294a0f6ccc6b9c6a17e57a1bac3c567c9faf
---

# [SpriteAtlasExtensions](U2D.SpriteAtlasExtensions.md).SetIncludeInBuild

## Declaration

```csharp
public static void SetIncludeInBuild(U2D.SpriteAtlas spriteAtlas,
bool value);
```

### Description

Define if this sprite atlas's packed texture is included in the build with the [Sprite](Sprite.md) after packing is done.

Include this to ensure that the sprite refers to the atlas's packed texture at runtime.  
  
Conversely, the packed texture will not be in the build. It can be late bound to the sprite at runtime.
