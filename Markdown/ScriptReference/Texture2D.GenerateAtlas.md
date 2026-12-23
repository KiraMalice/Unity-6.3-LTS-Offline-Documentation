---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Texture2D.GenerateAtlas.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Texture2D.GenerateAtlas.html"
source_sha256: c08a9a61dc996397edb3052fd4ce77d8a3e14c6559562d647158ab64fc0cc6cc
---

# [Texture2D](Texture2D.md).GenerateAtlas

## Declaration

```csharp
public static bool GenerateAtlas(Vector2[] sizes,
int padding,
int atlasSize,
List<Rect> results);
```

### Parameters

| Parameter | Description |
| --- | --- |
| sizes | An array of rectangle dimensions. |
| padding | Amount of padding to insert between adjacent rectangles in the atlas. |
| atlasSize | The size of the atlas. |
| results | If the function succeeds, Unity populates this with the packed rectangles. |

### Returns

**bool**
Returns `true` if the function succeeds. Otherwise, returns `false`.

### Description

Packs a set of rectangles into a square atlas, with optional padding between rectangles.

Additional resources: [PackTextures](Texture2D.PackTextures.md).
