---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.VectorGraphics.VectorUtils.TessellateRectBorder.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.VectorGraphics.VectorUtils.TessellateRectBorder.html"
source_sha256: 8dd61a030c68499dc4e10e217deec70d6b97ca3dd8885c3c4bba12a5f6574eb3
---

# [VectorUtils](Unity.VectorGraphics.VectorUtils.md).TessellateRectBorder

## Declaration

```csharp
public static void TessellateRectBorder(Rect rect,
float halfThickness,
out Vector2[] vertices,
out ushort[] indices);
```

### Parameters

| Parameter | Description |
| --- | --- |
| rect | Rectangle to tessellate |
| halfThickness | The half-thickness of the border |
| vertices | The output vertices |
| indices | The output triangles |

### Description

Tessellates a rectangle border.
