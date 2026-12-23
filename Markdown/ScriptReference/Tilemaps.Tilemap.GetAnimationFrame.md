---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Tilemaps.Tilemap.GetAnimationFrame.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Tilemaps.Tilemap.GetAnimationFrame.html"
source_sha256: bf4a5de1992b04faf64d49dc566254fb5a45d7dfbc0f9a428869042356f64d45
---

# [Tilemap](Tilemaps.Tilemap.md).GetAnimationFrame

## Declaration

```csharp
public int GetAnimationFrame(Vector3Int position);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Grid cell position. |

### Returns

**int**
Returns the current animation frame. Returns -1 when there is no animation for the Tile at the given position.

### Description

Retrieves the current animation frame for a Tile at the given position.

This method returns the current animation frame for a Tile at the given position. If there is no animation for the Tile at the given position, then this returns -1.
