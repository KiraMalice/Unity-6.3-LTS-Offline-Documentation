---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Tilemaps.Tilemap.SetTilesBlock.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Tilemaps.Tilemap.SetTilesBlock.html"
source_sha256: ac480732945aa709546acae9d6b04e2a7e51b7e38923b397ae9fd3b0cb15e9dc
---

# [Tilemap](Tilemaps.Tilemap.md).SetTilesBlock

## Declaration

```csharp
public void SetTilesBlock(BoundsInt position,
TileBase[] tileArray);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Bounds to be filled. |
| tileArray | An array of [Tile](Tilemaps.Tile.md)s to be placed. |

### Description

Fills bounds with array of [Tile](Tilemaps.Tile.md)s.

This is meant for a more performant way to set Tiles as a batch, when compared to calling SetTile for every single Tile.
The bounds size must match the array size. For example bounds of 1x2x3 needs an array length of 6.

```csharp
// Fill area on Tilemap with checkerboard pattern of tileA and tileB
using UnityEngine;
using UnityEngine.Tilemaps;

public class ExampleClass : MonoBehaviour
{
    public TileBase tileA;
    public TileBase tileB;
    public BoundsInt area;

    void Start()
    {
        TileBase[] tileArray = new TileBase[area.size.x * area.size.y * area.size.z];
        for (int index = 0; index < tileArray.Length; index++)
        {
            tileArray[index] = index % 2 == 0 ? tileA : tileB;
        }
        Tilemap tilemap = GetComponent<Tilemap>();
        tilemap.SetTilesBlock(area, tileArray);
    }
}
```

Refer to [Scriptable Tiles](../Manual/Tilemap-ScriptableTiles-TileBase.md) and [Tilemap](../Manual/class-Tilemap.md) for more information.
