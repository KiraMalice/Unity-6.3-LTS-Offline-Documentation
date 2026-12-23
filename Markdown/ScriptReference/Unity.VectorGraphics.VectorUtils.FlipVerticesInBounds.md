---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.VectorGraphics.VectorUtils.FlipVerticesInBounds.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.VectorGraphics.VectorUtils.FlipVerticesInBounds.html"
source_sha256: 592055fd93dd508880e5d775367d85136ef74a471f97207222fd1105638c6252
---

# [VectorUtils](Unity.VectorGraphics.VectorUtils.md).FlipVerticesInBounds

## Declaration

```csharp
public static void FlipVerticesInBounds(IList<Vector2> vertices,
Rect bounds);
```

### Parameters

| Parameter | Description |
| --- | --- |
| vertices | The vertices to realign |
| bounds | The bounds into which the vertices will be realigned |

### Description

Flip the vertices (in-place) inside their axis-aligned bounding-box.
