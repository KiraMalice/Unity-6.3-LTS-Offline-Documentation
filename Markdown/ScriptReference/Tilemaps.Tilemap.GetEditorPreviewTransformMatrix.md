---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Tilemaps.Tilemap.GetEditorPreviewTransformMatrix.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Tilemaps.Tilemap.GetEditorPreviewTransformMatrix.html"
source_sha256: 03715c0c3e0b2a6d5956e331659db00620e557ece9a9f4b7ff8f1ec4cf275f11
---

# [Tilemap](Tilemaps.Tilemap.md).GetEditorPreviewTransformMatrix

## Declaration

```csharp
public Matrix4x4 GetEditorPreviewTransformMatrix(Vector3Int position);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Position of the editor preview [Tile](Tilemaps.Tile.md) on the [Tilemap](Tilemaps.Tilemap.md). |

### Returns

**Matrix4x4**
The transform matrix.

### Description

Gets the transform matrix of an editor preview [Tile](Tilemaps.Tile.md) given the XYZ coordinates of a cell in the [Tilemap](Tilemaps.Tilemap.md).

Refer to [Scriptable Tiles](../Manual/Tilemap-ScriptableTiles-TileBase.md) and [Tilemap](../Manual/class-Tilemap.md) for more information.
