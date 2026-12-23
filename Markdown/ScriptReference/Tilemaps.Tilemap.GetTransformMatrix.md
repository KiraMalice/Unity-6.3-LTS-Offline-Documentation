---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Tilemaps.Tilemap.GetTransformMatrix.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Tilemaps.Tilemap.GetTransformMatrix.html"
source_sha256: 28a1eaccc95b06dd9bd9719e46a04f63e618c69c747e20478c2d962ff7b5771a
---

# [Tilemap](Tilemaps.Tilemap.md).GetTransformMatrix

## Declaration

```csharp
public Matrix4x4 GetTransformMatrix(Vector3Int position);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Position of the [Tile](Tilemaps.Tile.md) on the [Tilemap](Tilemaps.Tilemap.md). |

### Returns

**Matrix4x4**
The transform matrix.

### Description

Gets the transform matrix of a [Tile](Tilemaps.Tile.md) given the XYZ coordinates of a cell in the [Tilemap](Tilemaps.Tilemap.md).

Refer to [Scriptable Tiles](../Manual/Tilemap-ScriptableTiles-TileBase.md) and [Tilemap](../Manual/class-Tilemap.md) for more information.
