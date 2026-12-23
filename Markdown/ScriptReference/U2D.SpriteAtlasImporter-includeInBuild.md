---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/U2D.SpriteAtlasImporter-includeInBuild.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/U2D.SpriteAtlasImporter-includeInBuild.html"
source_sha256: 41a81cea70c49d40011d87e2a3bdf6025a6547756ae5a91ec3c7ceef3a93a026
---

# [SpriteAtlasImporter](U2D.SpriteAtlasImporter.md).includeInBuild

## Declaration

```csharp
public bool includeInBuild;
```

### Description

Property to get/set whether this Sprite Atlas is marked to be included in the build.

Include this method to ensure that the Sprite refers to the Sprite Atlas's packed Texture at runtime.
Conversely, the packed texture will not be in the build. It can be late bound to the sprite at runtime.
