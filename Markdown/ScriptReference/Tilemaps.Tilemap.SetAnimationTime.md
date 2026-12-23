---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Tilemaps.Tilemap.SetAnimationTime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Tilemaps.Tilemap.SetAnimationTime.html"
source_sha256: 8b1c31e98ea0cc0c30ba121bb66e676827d69ff963ca5a5ee36076bf59691292
---

# [Tilemap](Tilemaps.Tilemap.md).SetAnimationTime

## Declaration

```csharp
public void SetAnimationTime(Vector3Int position,
float time);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | The grid cell position. |
| time | The running animation time in seconds. |

### Description

Sets the running animation time for a Tile at the given position.

Use this to set the running animation of a Tile at the given position to a particular frame of the animation or to synchronize the animation time between different Tiles.
