---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.VectorGraphics.VectorUtils.RealignVerticesInBounds.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.VectorGraphics.VectorUtils.RealignVerticesInBounds.html"
source_sha256: 2af0c5fc6204ab60b77d87d29457977dc4d5d2cb3e4bc183a318ace843d7d090
---

# [VectorUtils](Unity.VectorGraphics.VectorUtils.md).RealignVerticesInBounds

## Declaration

```csharp
public static void RealignVerticesInBounds(IList<Vector2> vertices,
Rect bounds,
bool flip);
```

### Parameters

| Parameter | Description |
| --- | --- |
| vertices | The vertices to realign |
| bounds | The bounds into which the vertices will be realigned |
| flip | A boolean indicating whether to flip the coordinates on the Y axis |

### Description

Realigns the vertices (in-place) inside their axis-aligned bounding-box.
