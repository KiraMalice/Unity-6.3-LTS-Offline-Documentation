---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Tilemaps.ITilemap.GetTransformMatrix.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Tilemaps.ITilemap.GetTransformMatrix.html"
source_sha256: 45c60928bf3d19f912084378ac5379c1222eb02aa2509b51329eb01a54d1f97a
---

# [ITilemap](Tilemaps.ITilemap.md).GetTransformMatrix

## Declaration

```csharp
public Matrix4x4 GetTransformMatrix(Vector3Int position);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Position of the Tile on the [Tilemap](Tilemaps.Tilemap.md). |

### Returns

**Matrix4x4**
The transform matrix.

### Description

Gets the transform matrix of a Tile given the XYZ coordinates of a cell in the Tilemap.

Refer to [Scriptable Tiles](../Manual/Tilemap-ScriptableTiles-TileBase.md) and [Tilemap](../Manual/class-Tilemap.md) for more information.
