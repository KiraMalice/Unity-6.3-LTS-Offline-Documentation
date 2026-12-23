---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Tilemaps.Tilemap.GetObjectToInstantiate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Tilemaps.Tilemap.GetObjectToInstantiate.html"
source_sha256: dc882e8eca5e9d15751fc20bccfcddfe6117e4c7ecfe3250f8a5f67999fbb849
---

# [Tilemap](Tilemaps.Tilemap.md).GetObjectToInstantiate

## Declaration

```csharp
public GameObject GetObjectToInstantiate(Vector3Int position);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | The position of the [Tile](Tilemaps.Tile.md) on the [Tilemap](Tilemaps.Tilemap.md). |

### Returns

**GameObject**
Returns the [GameObject](GameObject.md) to be instantiated by the [Tile](Tilemaps.Tile.md) at the position.

### Description

Gets the [GameObject](GameObject.md) which will be instantiated by a [Tile](Tilemaps.Tile.md) given the XYZ coordinates of a cell in the [Tilemap](Tilemaps.Tilemap.md).

Refer to [Scriptable Tiles](../Manual/Tilemap-ScriptableTiles-TileBase.md) and [Tilemap](../Manual/class-Tilemap.md) for more information.
