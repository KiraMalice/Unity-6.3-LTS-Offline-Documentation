---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SpriteRenderer-maskInteraction.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SpriteRenderer-maskInteraction.html"
source_sha256: 6d26814288a0cf4643d1fe8d7e0cdddb9386d7fc0eda2f0881864e60de4e47a2
---

# [SpriteRenderer](SpriteRenderer.md).maskInteraction

## Declaration

```csharp
public SpriteMaskInteraction maskInteraction;
```

### Description

Specifies how the sprite interacts with the masks.

Sprites by default do not interact with Sprite Masks, and remain at their original visibility even when overlapping masks. Set this value to either VisibleInsideMask or VisibleOutsideMask to have the Sprites interact with Sprite Masks. Set this value to VisibleInsideMask to have the Sprite visible within a mask, and set to VisibleOutsideMask to achieve the inverse effect.
