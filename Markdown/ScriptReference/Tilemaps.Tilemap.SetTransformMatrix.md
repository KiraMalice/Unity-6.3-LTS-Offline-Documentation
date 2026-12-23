---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Tilemaps.Tilemap.SetTransformMatrix.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Tilemaps.Tilemap.SetTransformMatrix.html"
source_sha256: 0cd297ad751783ce6e04ec4d5fb04afd637f6ee4b659aeb41ceb7704ba14e11e
---

# [Tilemap](Tilemaps.Tilemap.md).SetTransformMatrix

## Declaration

```csharp
public void SetTransformMatrix(Vector3Int position,
Matrix4x4 transform);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Position of the Tile on the [Tilemap](Tilemaps.Tilemap.md). |
| transform | The transform matrix. |

### Description

Sets the transform matrix of a [Tile](Tilemaps.Tile.md) given the XYZ coordinates of a cell in the [Tilemap](Tilemaps.Tilemap.md).

Note that if the Tile has set [TileFlags.LockTransform](Tilemaps.TileFlags.LockTransform.md), then this matrix has no effect.

```csharp
// Rotate the tile in (0,0,0) 90 degrees
using UnityEngine;
using UnityEngine.Tilemaps;

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        Tilemap tilemap = GetComponent<Tilemap>();
        Matrix4x4 matrix = Matrix4x4.TRS(Vector3.zero, Quaternion.Euler(0f, 0f, 90f), Vector3.one);
        tilemap.SetTransformMatrix(new Vector3Int(0, 0, 0), matrix);
    }
}
```

Refer to [Scriptable Tiles](../Manual/Tilemap-ScriptableTiles-TileBase.md) and [Tilemap](../Manual/class-Tilemap.md) for more information.
