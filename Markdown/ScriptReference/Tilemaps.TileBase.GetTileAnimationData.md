---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Tilemaps.TileBase.GetTileAnimationData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Tilemaps.TileBase.GetTileAnimationData.html"
source_sha256: 4dc2b26f0f47ab21c9272fc2cbda81405a7bc0ffa1761c07d0d48ba4194e10a2
---

# [TileBase](Tilemaps.TileBase.md).GetTileAnimationData

## Declaration

```csharp
public bool GetTileAnimationData(Vector3Int position,
Tilemaps.ITilemap tilemap,
ref Tilemaps.TileAnimationData tileAnimationData);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Position of the Tile on the [Tilemap](Tilemaps.Tilemap.md). |
| tilemap | The [Tilemap](Tilemaps.Tilemap.md) the tile is present on. |
| tileAnimationData | Data to run an animation on the tile. |

### Returns

**bool**
Whether the call was successful.

### Description

Retrieves any tile animation data from the scripted tile.

Implement this and fill in the [TileAnimationData](Tilemaps.TileAnimationData.md) to have the [Tilemap](Tilemaps.Tilemap.md) run an animation for the tile.

```csharp
using UnityEngine;
using UnityEngine.Tilemaps;

// Tile that plays an animated loops of sprites
[CreateAssetMenu]
public class AnimatedTile : TileBase
{
    public Sprite[] m_AnimatedSprites;
    public float m_AnimationSpeed = 1f;
    public float m_AnimationStartTime;

    public override void GetTileData(Vector3Int location, ITilemap tileMap, ref TileData tileData)
    {
        if (m_AnimatedSprites != null && m_AnimatedSprites.Length > 0)
        {
            tileData.sprite = m_AnimatedSprites[m_AnimatedSprites.Length - 1];
        }
    }

    public override bool GetTileAnimationData(Vector3Int location, ITilemap tileMap, ref TileAnimationData tileAnimationData)
    {
        if (m_AnimatedSprites != null && m_AnimatedSprites.Length > 0)
        {
            tileAnimationData.animatedSprites = m_AnimatedSprites;
            tileAnimationData.animationSpeed = m_AnimationSpeed;
            tileAnimationData.animationStartTime = m_AnimationStartTime;
            return true;
        }
        return false;
    }
}
```
