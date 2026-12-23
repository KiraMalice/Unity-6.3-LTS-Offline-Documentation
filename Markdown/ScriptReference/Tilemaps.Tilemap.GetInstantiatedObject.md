---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Tilemaps.Tilemap.GetInstantiatedObject.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Tilemaps.Tilemap.GetInstantiatedObject.html"
source_sha256: 079cebd656fc2703717a5452c04f1593d7223756e0644daa4c39993f790027e1
---

# [Tilemap](Tilemaps.Tilemap.md).GetInstantiatedObject

## Declaration

```csharp
public GameObject GetInstantiatedObject(Vector3Int position);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Position of the Tile on the [Tilemap](Tilemaps.Tilemap.md). |

### Returns

**GameObject**
[GameObject](GameObject.md) instantiated by the [Tile](Tilemaps.Tile.md) at the position.

### Description

Gets the [GameObject](GameObject.md) instantiated by a [Tile](Tilemaps.Tile.md) given the XYZ coordinates of a cell in the [Tilemap](Tilemaps.Tilemap.md).

Refer to [Scriptable Tiles](../Manual/Tilemap-ScriptableTiles-TileBase.md) and [Tilemap](../Manual/class-Tilemap.md) for more information.
