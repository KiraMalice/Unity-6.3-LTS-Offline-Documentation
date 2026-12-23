---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/U2D.SpriteDataAccessExtensions.GetIndices.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/U2D.SpriteDataAccessExtensions.GetIndices.html"
source_sha256: 06dc17972726021bf1c5dfe9fa960bb0ee010e8959cc1cc823531454eed67a0d
---

# [SpriteDataAccessExtensions](U2D.SpriteDataAccessExtensions.md).GetIndices

## Declaration

```csharp
public static NativeArray<ushort> GetIndices(Sprite sprite);
```

### Returns

**NativeArray<ushort>**
A read-only list of indices indicating how the triangles are formed between the vertices. The array is marked as undisposable.

### Description

Returns a list of indices. This is the same as Sprite.triangle.
