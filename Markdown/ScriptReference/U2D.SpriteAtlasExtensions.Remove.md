---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/U2D.SpriteAtlasExtensions.Remove.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/U2D.SpriteAtlasExtensions.Remove.html"
source_sha256: a32467a9eba6db414aad8b2b8ce22f59d60b4c7db560c14482f62b740cf279b6
---

# [SpriteAtlasExtensions](U2D.SpriteAtlasExtensions.md).Remove

## Declaration

```csharp
public static void Remove(U2D.SpriteAtlas spriteAtlas,
Object[] objects);
```

### Parameters

| Parameter | Description |
| --- | --- |
| objects | Object in the array you wish to remove. |

### Description

Remove objects from the atlas's packable objects list.

If there are multiple of the exact same Object stored inside the atlas, all copies will be removed at once.  
  
Additional resources: [SpriteAtlasExtensions.Add](U2D.SpriteAtlasExtensions.Add.md).
