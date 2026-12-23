---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Tilemaps.Tilemap.SetEditorPreviewColor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Tilemaps.Tilemap.SetEditorPreviewColor.html"
source_sha256: 0a8c8cf61c9d3563235499eb7e0e92dc9abf7c0fedab9f84c81e6a874899cfda
---

# [Tilemap](Tilemaps.Tilemap.md).SetEditorPreviewColor

## Declaration

```csharp
public void SetEditorPreviewColor(Vector3Int position,
Color color);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Position of the editor preview Tile on the [Tilemap](Tilemaps.Tilemap.md). |
| color | Color to set the editor preview [Tile](Tilemaps.Tile.md) to at the XYZ coordinate. |

### Description

Sets the color of an editor preview [Tile](Tilemaps.Tile.md) given the XYZ coordinates of a cell in the [Tilemap](Tilemaps.Tilemap.md).

The editor preview Tile is used for previewing possible additions to the [Tilemap](../Manual/class-Tilemap.md).
