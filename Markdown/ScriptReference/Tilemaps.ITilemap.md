---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Tilemaps.ITilemap.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Tilemaps.ITilemap.html"
source_sha256: 5906dc0913a5f2fc0da19ee1f08beb28b7cc2e1b4beec8e12f6b6fd19aa74bd0
---

# ITilemap

class in
UnityEngine.Tilemaps

/

Implemented in:[UnityEngine.TilemapModule](UnityEngine.TilemapModule.md)

## Declaration

```csharp

```

### Description

Class passed onto Tiles when information is queried from the Tiles.

This handles editor preview [tiles](../Manual/Tilemap-ScriptableTiles-TileBase.md) when painting on a [Tilemap](Tilemaps.Tilemap.md) in Editor mode.

### Properties

| Property | Description |
| --- | --- |
| [cellBounds](Tilemaps.ITilemap-cellBounds.md) | Returns the boundaries of the Tilemap in cell size. |
| [localBounds](Tilemaps.ITilemap-localBounds.md) | Returns the boundaries of the Tilemap in local space size. |
| [origin](Tilemaps.ITilemap-origin.md) | The origin of the Tilemap in cell position. |
| [size](Tilemaps.ITilemap-size.md) | The size of the Tilemap in cells. |

### Constructors

| Constructor | Description |
| --- | --- |
| [ITilemap](Tilemaps.ITilemap-ctor.md) | Initializes and returns an instance of ITilemap. |

### Public Methods

| Method | Description |
| --- | --- |
| [GetColor](Tilemaps.ITilemap.GetColor.md) | Gets the color of a Tile given the XYZ coordinates of a cell in the Tilemap. |
| [GetComponent](Tilemaps.ITilemap.GetComponent.md) | Returns the component of type T if the GameObject of the tile map has one attached, null if it doesn't. |
| [GetSprite](Tilemaps.ITilemap.GetSprite.md) | Gets the Sprite used in a Tile given the XYZ coordinates of a cell in the Tilemap. |
| [GetTile](Tilemaps.ITilemap.GetTile.md) | Gets the Tile at the given XYZ coordinates of a cell in the Tilemap. |
| [GetTileFlags](Tilemaps.ITilemap.GetTileFlags.md) | Gets the Tile Flags of the Tile at the given position. |
| [GetTransformMatrix](Tilemaps.ITilemap.GetTransformMatrix.md) | Gets the transform matrix of a Tile given the XYZ coordinates of a cell in the Tilemap. |
| [RefreshTile](Tilemaps.ITilemap.RefreshTile.md) | Refreshes a Tile at the given XYZ coordinates of a cell in the :Tilemap. |

### Operators

| Operator | Description |
| --- | --- |
| [ITilemap](Tilemaps.ITilemap-operator_Tilemap.md) | Tilemap can be implicitly converted to ITilemap. |
