---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SpriteDrawMode.Sliced.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SpriteDrawMode.Sliced.html"
source_sha256: d4691334133da957eb25bb205d12c6bd13b910f196536bcdd7cffafa779d7b19
---

# [SpriteDrawMode](SpriteDrawMode.md).Sliced

## Declaration

```csharp

```

### Description

The SpriteRenderer will render the sprite as a 9-slice image where the corners will remain constant and the other sections will scale.

When resizing a 9-sliced sprite the corners will remain unscaled while the other sections will be scaled. Note: For this method to work properly the Sprite assigned to [SpriteRenderer.sprite](SpriteRenderer-sprite.md) needs to have [Sprite.border](Sprite-border.md) defined.
