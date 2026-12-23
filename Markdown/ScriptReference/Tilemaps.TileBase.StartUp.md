---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Tilemaps.TileBase.StartUp.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Tilemaps.TileBase.StartUp.html"
source_sha256: 2f9f483878ee9571a9d6c44026071839d5d5963f22bb83366917ffaf43882235
---

# [TileBase](Tilemaps.TileBase.md).StartUp

## Declaration

```csharp
public bool StartUp(Vector3Int position,
Tilemaps.ITilemap tilemap,
GameObject go);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Position of the Tile on the [Tilemap](Tilemaps.Tilemap.md). |
| tilemap | The [Tilemap](Tilemaps.Tilemap.md) the tile is present on. |
| go | The [GameObject](GameObject.md) instantiated for the Tile. |

### Returns

**bool**
Whether the call was successful.

### Description

StartUp is called on the first frame of the running Scene.

Use this to set values for the instantiated [GameObject](GameObject.md) or run any logic at the beginning of the Scene.

```csharp
using UnityEngine;
using UnityEngine.Tilemaps;

// Tile that instantiates a GameObject on Start and assigns a random rotation to the instanced GameObject
[CreateAssetMenu]
public class RandomRotationStartupTile : TileBase
{
    public Sprite m_Sprite;
    public GameObject m_Prefab;

    public override void GetTileData(Vector3Int location, ITilemap tilemap, ref TileData tileData)
    {
        tileData.sprite = m_Sprite;
        tileData.gameObject = m_Prefab;
    }

    public override bool StartUp(Vector3Int location, ITilemap tilemap, GameObject go)
    {
        if (go != null)
        {
            go.transform.rotation = Random.rotation;
        }
        return true;
    }
}
```
