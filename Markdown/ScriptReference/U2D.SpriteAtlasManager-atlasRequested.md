---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/U2D.SpriteAtlasManager-atlasRequested.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/U2D.SpriteAtlasManager-atlasRequested.html"
source_sha256: 3508e976d7c45f493caa941c63cc98be2ac5c99972ace51bf16949b954b4d7a0
---

# [SpriteAtlasManager](U2D.SpriteAtlasManager.md).atlasRequested

## Declaration

```csharp

```

### Description

Trigger when any [Sprite](Sprite.md) was bound to [SpriteAtlas](U2D.SpriteAtlas.md) but couldn't locate the atlas asset during runtime.

This usually means the sprite was packed to an atlas which is not included in build  
  
This callback does not expect an immediate response from the user. Instead, it passes on a System.Action. The user can load the atlas object later and use this System.Action to pass back the loaded atlas.

```csharp
using UnityEngine;
using UnityEngine.U2D;

public class AtlasLoader : MonoBehaviour
{
    void OnEnable()
    {
        SpriteAtlasManager.atlasRequested += RequestAtlas;
    }

    void OnDisable()
    {
        SpriteAtlasManager.atlasRequested -= RequestAtlas;
    }

    void RequestAtlas(string tag, System.Action<SpriteAtlas> callback)
    {
        var sa = Resources.Load<SpriteAtlas>(tag);
        callback(sa);
    }
}
```

Additional resources: U2D.SpriteAtlasManager.RequestAtlasCallback.
