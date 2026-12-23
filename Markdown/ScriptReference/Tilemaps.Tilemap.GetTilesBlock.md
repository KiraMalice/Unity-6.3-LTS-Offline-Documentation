---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Tilemaps.Tilemap.GetTilesBlock.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Tilemaps.Tilemap.GetTilesBlock.html"
source_sha256: 38cb7964eeb715367a1146d07edc26c01872a46ca554ff0fbe2811a7c1f6277e
---

# [Tilemap](Tilemaps.Tilemap.md).GetTilesBlock

## Declaration

```csharp
public TileBase[] GetTilesBlock(BoundsInt bounds);
```

### Parameters

| Parameter | Description |
| --- | --- |
| bounds | The bounds to retrieve from. |

### Returns

**TileBase[]**
The array of [Tile](Tilemaps.Tile.md)s at the given bounds.

### Description

Retrieves an array of Tiles with the given bounds.

This is meant for more a performant way to get Tiles as a batch, when compared to calling GetTile for every single position.
The bounds size must match the array size. For example bounds of 1x2x3 needs an array length of 6.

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
        TileBase[] tileArray = tilemap.GetTilesBlock(area);
        for (int index = 0; index < tileArray.Length; index++)
        {
            print(tileArray[index]);
        }
    }
}
```
