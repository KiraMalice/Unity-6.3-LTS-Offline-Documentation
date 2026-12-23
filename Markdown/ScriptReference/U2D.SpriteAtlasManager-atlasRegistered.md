---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/U2D.SpriteAtlasManager-atlasRegistered.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/U2D.SpriteAtlasManager-atlasRegistered.html"
source_sha256: ea08b5da0510449390063a0491c895e31d56ec8bcf9a6918543a56832f3b1df6
---

# [SpriteAtlasManager](U2D.SpriteAtlasManager.md).atlasRegistered

## Declaration

```csharp

```

### Description

Trigger when a [SpriteAtlas](U2D.SpriteAtlas.md) is registered via invoking the callback in [SpriteAtlasManager.atlasRequested](U2D.SpriteAtlasManager-atlasRequested.md).

```csharp
using UnityEngine;
using UnityEngine.U2D;

public class AtlasRegistrationListener : MonoBehaviour
{
    void OnEnable()
    {
        SpriteAtlasManager.atlasRegistered += AtlasRegistered;
    }

    void OnDisable()
    {
        SpriteAtlasManager.atlasRegistered -= AtlasRegistered;
    }

    void AtlasRegistered(SpriteAtlas spriteAtlas)
    {
        Debug.LogFormat("Registered {0}.", spriteAtlas.name);
    }
}
```

Additional resources: [SpriteAtlasManager.atlasRegistered](U2D.SpriteAtlasManager-atlasRegistered.md).
