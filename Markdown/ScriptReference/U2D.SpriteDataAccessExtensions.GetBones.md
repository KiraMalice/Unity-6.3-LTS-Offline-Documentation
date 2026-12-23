---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/U2D.SpriteDataAccessExtensions.GetBones.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/U2D.SpriteDataAccessExtensions.GetBones.html"
source_sha256: 0de01b685899e0dbc8c423329ee1917b1dac83996f4df77a33306f75419d2eb8
---

# [SpriteDataAccessExtensions](U2D.SpriteDataAccessExtensions.md).GetBones

## Declaration

```csharp
public static SpriteBone[] GetBones(Sprite sprite);
```

### Parameters

| Parameter | Description |
| --- | --- |
| sprite | The sprite to get the list of SpriteBone from. |

### Returns

**SpriteBone[]**
An array of SpriteBone that belongs to this Sprite.

### Description

Returns a list of SpriteBone in this Sprite.

SpriteBone is a richer set of information about the bind pose that this Sprite contains. It is useful for reconstructing the runtime skeleton for this Sprite and perform various other operations like resolving the bone path. It is via information in SpriteBone that the system knows if a sprite could be bound to a specific hierarchy.
