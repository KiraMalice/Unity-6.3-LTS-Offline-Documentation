---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Tilemaps.TilemapRenderer-chunkCullingBounds.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Tilemaps.TilemapRenderer-chunkCullingBounds.html"
source_sha256: 3a5cfb5d78a9a8d3b7de1816e7dfca630bc76b2dd914af6f2b3241ac8a59888b
---

# [TilemapRenderer](Tilemaps.TilemapRenderer.md).chunkCullingBounds

## Declaration

```csharp
public Vector3 chunkCullingBounds;
```

### Description

Bounds used for culling of [Tilemap](Tilemaps.Tilemap.md) chunks.

These bounds extend the boundary of Tilemap chunks and are used for culling. This helps to ensure that oversized Sprites will not be clipped during culling for the [TilemapRenderer](Tilemaps.TilemapRenderer.md).
