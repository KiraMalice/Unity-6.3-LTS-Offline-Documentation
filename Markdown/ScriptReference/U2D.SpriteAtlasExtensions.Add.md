---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/U2D.SpriteAtlasExtensions.Add.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/U2D.SpriteAtlasExtensions.Add.html"
source_sha256: 37663e0e2d3061ead33063759d6d7ec17ed750703238ea91d0a3ad2c18a7f2ed
---

# [SpriteAtlasExtensions](U2D.SpriteAtlasExtensions.md).Add

## Declaration

```csharp
public static void Add(U2D.SpriteAtlas spriteAtlas,
Object[] objects);
```

### Parameters

| Parameter | Description |
| --- | --- |
| objects | Array of Object to be packed into the atlas. |

### Description

Add an array of Assets to the packable objects list.

At this moment, only [Sprite](Sprite.md), [Texture2D](Texture2D.md) and the Folder are allowed to be packable objects.  
  
 - "Sprite" will be packed directly.  
- Each "sprite" in the "Texture2D" will be packed.  
- Folder will be traversed. Each "Texture2D" child will be packed. Sub folder will be traversed.
