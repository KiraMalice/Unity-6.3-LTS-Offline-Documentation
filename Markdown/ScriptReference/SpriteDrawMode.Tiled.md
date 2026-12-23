---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SpriteDrawMode.Tiled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SpriteDrawMode.Tiled.html"
source_sha256: c9eccbd5c49c44b8cd149fabb414988decffde053cc283e5006cd42b144f5399
---

# [SpriteDrawMode](SpriteDrawMode.md).Tiled

## Declaration

```csharp

```

### Description

The SpriteRenderer will render the sprite as a 9-slice image where the corners will remain constant and the other sections will tile.

In this draw mode, the corners will remain unscaled while the other sections will be repeated instead of stretched. It uses the [Sprite.border](Sprite-border.md) value to determine how each part (border and center) should be tiled.
