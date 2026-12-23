---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/U2D.SpriteAtlasExtensions.SetMasterAtlas.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/U2D.SpriteAtlasExtensions.SetMasterAtlas.html"
source_sha256: c02162745f1835c86841697834fc3482be01d63bad86bfe85c893eb5ebd81a39
---

# [SpriteAtlasExtensions](U2D.SpriteAtlasExtensions.md).SetMasterAtlas

## Declaration

```csharp
public static void SetMasterAtlas(U2D.SpriteAtlas spriteAtlas,
U2D.SpriteAtlas value);
```

### Description

Set an atlas to be the master atlas.

Setting a valid master atlas will not turn this into a variant Sprite Atlas. You have to use [SpriteAtlasExtensions.SetIsVariant](U2D.SpriteAtlasExtensions.SetIsVariant.md) to make it a variant.
