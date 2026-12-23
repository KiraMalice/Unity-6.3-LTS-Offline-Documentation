---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainTools.PaintContext.ApplyDelayedActions.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainTools.PaintContext.ApplyDelayedActions.html"
source_sha256: 60dafd9d7e82d7a1febe341ed5f5e85bf247241cca72fe2aa14260ba5537ce7c
---

# [PaintContext](TerrainTools.PaintContext.md).ApplyDelayedActions

## Declaration

```csharp
public static void ApplyDelayedActions();
```

### Description

Flushes the delayed actions created by PaintContext heightmap and alphamap modifications.

Expensive updates that would cause performance issues during painting and sculpting are deferred until the user finishes interacting with them.
[PaintContext.ScatterAlphamap](TerrainTools.PaintContext.ScatterAlphamap.md) creates a delayed action to rebuild basemap LOD textures.
[PaintContext.ScatterHeightmap](TerrainTools.PaintContext.ScatterHeightmap.md) creates a delayed action to rebuild collision, physics, pixel error metrics, visibility bounding boxes, and grass, tree, and detail positions.
ApplyDelayedActions will immediately apply these delayed actions.
ApplyDelayedActions is called automatically on mouse button up, and when the terrain inspector is closed (OnDisable).
