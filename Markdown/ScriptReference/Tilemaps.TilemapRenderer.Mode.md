---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Tilemaps.TilemapRenderer.Mode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Tilemaps.TilemapRenderer.Mode.html"
source_sha256: 4684bcfb36496eed5ccff907a2105bb7d453c237b4cfa555f963a749790c74c5
---

# Mode

enumeration

## Declaration

```csharp

```

### Description

Determines how the [TilemapRenderer](Tilemaps.TilemapRenderer.md) should batch the [sprites](../Manual/Sprites.md) from [tiles](../Manual/Tilemap-ScriptableTiles-TileBase.md) for rendering.

### Properties

| Property | Description |
| --- | --- |
| [Chunk](Tilemaps.TilemapRenderer.Mode.Chunk.md) | Batches each Sprite from the Tilemap into grouped chunks to be rendered. |
| [Individual](Tilemaps.TilemapRenderer.Mode.Individual.md) | Sends each Sprite from the Tilemap to be rendered individually. |
| [SRPBatch](Tilemaps.TilemapRenderer.Mode.SRPBatch.md) | Sends batchable Sprites from the Tilemap in chunks to be rendered and can be batched using the Scriptable Render Pipeline (SRP) batching system. |
