---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/U2D.SpriteDataAccessExtensions.SetIndices.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/U2D.SpriteDataAccessExtensions.SetIndices.html"
source_sha256: 86fa36301b7fb5e1ee572299011225050f56602630985ac1a746dd519cd817c7
---

# [SpriteDataAccessExtensions](U2D.SpriteDataAccessExtensions.md).SetIndices

## Declaration

```csharp
public static void SetIndices(Sprite sprite,
NativeArray<ushort> src);
```

### Parameters

| Parameter | Description |
| --- | --- |
| src | The list of indices for this Sprite. The array must be disposed of by the caller. |

### Description

Set the indices for this Sprite. This is the same as Sprite.triangle.
