---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Tilemaps.TileBase.GetTileData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Tilemaps.TileBase.GetTileData.html"
source_sha256: aa748765009fb97b9221eb9714101a0e22dc6945d0f513850fb51513104ec882
---

# [TileBase](Tilemaps.TileBase.md).GetTileData

## Declaration

```csharp
public void GetTileData(Vector3Int position,
Tilemaps.ITilemap tilemap,
ref Tilemaps.TileData tileData);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Position of the Tile on the [Tilemap](Tilemaps.Tilemap.md). |
| tilemap | The [Tilemap](Tilemaps.Tilemap.md) the tile is present on. |
| tileData | Data to render the tile. |

### Returns

**void**
Whether the call was successful.

### Description

Retrieves any tile rendering data from the scripted tile.

Implement this and fill in the [TileData](Tilemaps.TileData.md) to have the [Tilemap](Tilemaps.Tilemap.md) to render the tile.

```csharp
using UnityEngine;
using UnityEngine.Tilemaps;

// Tile that repeats two sprites in checkerboard pattern
[CreateAssetMenu]
public class CheckerboardTile : TileBase
{
    public Sprite spriteA;
    public Sprite spriteB;

    public override void GetTileData(Vector3Int position, ITilemap tilemap, ref TileData tileData)
    {
        bool evenCell = Mathf.Abs(position.y + position.x) % 2 > 0;
        tileData.sprite = evenCell ? spriteA : spriteB;
    }
}
```
