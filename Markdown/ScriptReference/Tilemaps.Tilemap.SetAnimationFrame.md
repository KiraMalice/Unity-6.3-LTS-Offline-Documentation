---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Tilemaps.Tilemap.SetAnimationFrame.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Tilemaps.Tilemap.SetAnimationFrame.html"
source_sha256: 7b5b0f6d10d8693fc00086052a58ce8f48edf011033b3c9404d29c3c58a9e88e
---

# [Tilemap](Tilemaps.Tilemap.md).SetAnimationFrame

## Declaration

```csharp
public void SetAnimationFrame(Vector3Int position,
int frame);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | The grid cell position. |
| frame | The animation frame to set to. |

### Description

Sets the current animation frame for a Tile at the given position.

Use this to set the running animation of a Tile at the given position to a particular frame of the animation or to synchronize the animation time between different Tiles. This will set the animation time of the Tile to the beginning of the animation frame.
