---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Sprites.DataUtility.GetPadding.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Sprites.DataUtility.GetPadding.html"
source_sha256: 70694d367f4d58be617eea4d7b6bbb5b80d3a85ca761e1102129abc4fe99306e
---

# [DataUtility](Sprites.DataUtility.md).GetPadding

## Declaration

```csharp
public static Vector4 GetPadding(Sprite sprite);
```

### Description

Return the padding on the sprite.

If the sprite has been packed it is possible that edges have been cliped from the source sprite. This will give the edge clipped size in pixels for each edge (x=left, y=bottom, z=right, w=top).
