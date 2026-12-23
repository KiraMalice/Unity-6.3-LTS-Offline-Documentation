---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Tilemaps.TilemapRenderer-maskInteraction.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Tilemaps.TilemapRenderer-maskInteraction.html"
source_sha256: 4fedee1a84557d109929b4feda164d6ef868e98b9ba46f6b58f99d370c8a22c1
---

# [TilemapRenderer](Tilemaps.TilemapRenderer.md).maskInteraction

## Declaration

```csharp
public SpriteMaskInteraction maskInteraction;
```

### Description

Specifies how the [Tilemap](Tilemaps.Tilemap.md) interacts with the masks.

Tilemaps by default do not interact with Sprite Masks, and remain at their original visibility even when overlapping masks. Set this value to either VisibleInsideMask or VisibleOutsideMask to have the Tilemap interact with Sprite Masks. Set this value to VisibleInsideMask to have the Tilemap visible within a mask, and set to VisibleOutsideMask to achieve the inverse effect.
