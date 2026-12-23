---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Tilemaps.Tilemap.SetEditorPreviewTransformMatrix.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Tilemaps.Tilemap.SetEditorPreviewTransformMatrix.html"
source_sha256: 81c19f6845138ed3b0ec3ac8c2911ea9960422b1cf0e1468efd4874834d335be
---

# [Tilemap](Tilemaps.Tilemap.md).SetEditorPreviewTransformMatrix

## Declaration

```csharp
public void SetEditorPreviewTransformMatrix(Vector3Int position,
Matrix4x4 transform);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Position of the editor preview Tile on the [Tilemap](Tilemaps.Tilemap.md). |
| transform | The transform matrix. |

### Description

Sets the transform matrix of an editor preview [Tile](Tilemaps.Tile.md) given the XYZ coordinates of a cell in the [Tilemap](Tilemaps.Tilemap.md).

The editor preview Tile is used for previewing possible additions to the [Tilemap](../Manual/class-Tilemap.md).
