---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Tilemaps.Tilemap.GetColliderType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Tilemaps.Tilemap.GetColliderType.html"
source_sha256: 8305e7615a7978c06be16f5ab3a5e552a26e68a7ec88f4bb53fd192a6e653c05
---

# [Tilemap](Tilemaps.Tilemap.md).GetColliderType

## Declaration

```csharp
public Tilemaps.Tile.ColliderType GetColliderType(Vector3Int position);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Position of the Tile on the [Tilemap](Tilemaps.Tilemap.md). |

### Returns

**ColliderType**
Collider type of the [Tile](Tilemaps.Tile.md) at the XYZ coordinate.

### Description

Gets the Collider type of a [Tile](Tilemaps.Tile.md) given the XYZ coordinates of a cell in the [Tilemap](Tilemaps.Tilemap.md).

Refer to [Scriptable Tiles](../Manual/Tilemap-ScriptableTiles-TileBase.md) and [Tilemap](../Manual/class-Tilemap.md) for more information.
