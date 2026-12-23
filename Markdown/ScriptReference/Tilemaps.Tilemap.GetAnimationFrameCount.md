---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Tilemaps.Tilemap.GetAnimationFrameCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Tilemaps.Tilemap.GetAnimationFrameCount.html"
source_sha256: 7d8a34b3669180b29c978c83deddb4e1821dd4d11f63916fe579b8104dbb5a3c
---

# [Tilemap](Tilemaps.Tilemap.md).GetAnimationFrameCount

## Declaration

```csharp
public int GetAnimationFrameCount(Vector3Int position);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Grid cell position. |

### Returns

**int**
Returns the number of animation frames. Returns 0 when there is no animation for the Tile at the given position.

### Description

Retrieves the number of animation frames for a Tile at the given position.

Returns 0 if there is no animation for a Tile at the given position.
