---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Tilemaps.Tilemap.SetTiles.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Tilemaps.Tilemap.SetTiles.html"
source_sha256: 7c65aefd73fc707afbf5c6953dcf03bafd805e87f912c976d8dda9156b65c16a
---

# [Tilemap](Tilemaps.Tilemap.md).SetTiles

## Declaration

```csharp
public void SetTiles(Vector3Int[] positionArray,
TileBase[] tileArray);
```

### Parameters

| Parameter | Description |
| --- | --- |
| positionArray | An array of positions of Tiles on the [Tilemap](Tilemaps.Tilemap.md). |
| tileArray | An array of [Tile](Tilemaps.Tile.md)s to be placed. |

### Description

Sets an array of [Tile](Tilemaps.Tile.md)s at the given XYZ coordinates of the corresponding cells in the [Tilemap](Tilemaps.Tilemap.md).

Refer to [Scriptable Tiles](../Manual/Tilemap-ScriptableTiles-TileBase.md) and [Tilemap](../Manual/class-Tilemap.md) for more information.

```csharp
// Fills Tilemap area with checkerboard pattern of tileA and tileB
using UnityEngine;
using UnityEngine.Tilemaps;

public class ExampleClass : MonoBehaviour
{
    public TileBase tileA;
    public TileBase tileB;
    public Vector2Int size;

    void Start()
    {
        Vector3Int[] positions = new Vector3Int[size.x * size.y];
        TileBase[] tileArray = new TileBase[positions.Length];

        for (int index = 0; index < positions.Length; index++)
        {
            positions[index] = new Vector3Int(index % size.x, index / size.y, 0);
            tileArray[index] = index % 2 == 0 ? tileA : tileB;
        }

        Tilemap tilemap = GetComponent<Tilemap>();
        tilemap.SetTiles(positions, tileArray);
    }
}
```

---

## Declaration

```csharp
public void SetTiles(TileChangeData[] tileChangeDataArray,
bool ignoreLockFlags);
```

### Parameters

| Parameter | Description |
| --- | --- |
| tileChangeDataArray | The array of [Tile](Tilemaps.Tile.md)s with additional properties to place. |
| ignoreLockFlags | Whether to ignore Lock Flags set in the Tile's TileFlags when applying Color and Transform changes from [TileChangeData](Tilemaps.TileChangeData.md). |

### Description

Sets an array of [Tile](Tilemaps.Tile.md)s with additonal properties at the given XYZ coordinates of the corresponding cells in the [Tilemap](Tilemaps.Tilemap.md). The Color and Transform of the [TileChangeData](Tilemaps.TileChangeData.md) will take precedence over the values from the [Tile](Tilemaps.Tile.md).

Refer to [Scriptable Tiles](../Manual/Tilemap-ScriptableTiles-TileBase.md) and [Tilemap](../Manual/class-Tilemap.md) for more information.
