---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/U2D.SpriteShapeRenderer-maskInteraction.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/U2D.SpriteShapeRenderer-maskInteraction.html"
source_sha256: 032a6795e8fe77bb67ea407ed3b331cba73867078b4e3ba481a160c9c3febef9
---

# [SpriteShapeRenderer](U2D.SpriteShapeRenderer.md).maskInteraction

## Declaration

```csharp
public SpriteMaskInteraction maskInteraction;
```

### Description

Specifies how the SpriteShape interacts with the masks.

SpriteShapes by default do not interact with Sprite Masks, and remain at their original visibility even when overlapping masks. Set this value to either VisibleInsideMask or VisibleOutsideMask to have the SpriteShape interact with Sprite Masks. Set this value to VisibleInsideMask to have the SpriteShape visible within a mask, and set to VisibleOutsideMask to achieve the inverse effect.
