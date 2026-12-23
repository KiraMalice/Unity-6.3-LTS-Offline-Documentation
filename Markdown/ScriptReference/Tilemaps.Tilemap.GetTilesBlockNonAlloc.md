---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Tilemaps.Tilemap.GetTilesBlockNonAlloc.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Tilemaps.Tilemap.GetTilesBlockNonAlloc.html"
source_sha256: b1727c47046e4615814d2616dc6e8d2037cf50d5704bbb6486aaf115cf5ed79f
---

# [Tilemap](Tilemaps.Tilemap.md).GetTilesBlockNonAlloc

## Declaration

```csharp
public int GetTilesBlockNonAlloc(BoundsInt bounds,
TileBase[] tiles);
```

### Parameters

| Parameter | Description |
| --- | --- |
| bounds | The bounds to retrieve from. |
| tiles | The array of [Tile](Tilemaps.Tile.md)s to contain the Tiles at the given bounds. |

### Returns

**int**
Returns the number of Tiles retrieved, including null entries.

### Description

Retrieves an array of Tiles with the given bounds.

This is meant for more a performant way to get Tiles as a batch, when compared to calling GetTile for every single position.
If the size of the arrays passed in as parameters are less than the number of Tiles within the range, the arrays will not be resized and the results will be limited.

```csharp
// Retrieves all Tiles from an area on the Tilemap and prints out the Tiles to console
using UnityEngine;
using UnityEngine.Tilemaps;

public class ExampleClass : MonoBehaviour
{
    public BoundsInt area;

    void Start()
    {
        Tilemap tilemap = GetComponent<Tilemap>();
        TileBase[] tileArray = new TileBase[16];
        int count = tilemap.GetTilesBlockNonAlloc(area, tileArray);
        for (int index = 0; index < count; index++)
        {
            print(tileArray[index]);
        }
    }
}
```
