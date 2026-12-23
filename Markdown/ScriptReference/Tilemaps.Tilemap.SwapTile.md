---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Tilemaps.Tilemap.SwapTile.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Tilemaps.Tilemap.SwapTile.html"
source_sha256: 83c5c23caecd7c7ff32cb9e96c3afaf842dbc879075fdf6addda98355c59c854
---

# [Tilemap](Tilemaps.Tilemap.md).SwapTile

## Declaration

```csharp
public void SwapTile(Tilemaps.TileBase changeTile,
Tilemaps.TileBase newTile);
```

### Parameters

| Parameter | Description |
| --- | --- |
| changeTile | Tile to swap. |
| newTile | Tile to swap to. |

### Description

Swaps all existing [Tile](Tilemaps.Tile.md)s of **changeTile** to **newTile** and refreshes all the swapped [Tile](Tilemaps.Tile.md)s.

```csharp
// Change all occurences of tileA into tileB
using UnityEngine;
using UnityEngine.Tilemaps;

public class ExampleClass : MonoBehaviour
{
    public TileBase tileA;
    public TileBase tileB;

    void Start()
    {
        Tilemap tilemap = GetComponent<Tilemap>();
        tilemap.SwapTile(tileA, tileB);
    }
}
```

Refer to [Scriptable Tiles](../Manual/Tilemap-ScriptableTiles-TileBase.md) and [Tilemap](../Manual/class-Tilemap.md) for more information.
