---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.VectorGraphics.VectorUtils.TessellatePath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.VectorGraphics.VectorUtils.TessellatePath.html"
source_sha256: 4c24c85f41cd8bcb90fdc94e8a04cca29728d54a572c87faf2d6cc3846b49046
---

# [VectorUtils](Unity.VectorGraphics.VectorUtils.md).TessellatePath

## Declaration

```csharp
public static void TessellatePath(Unity.VectorGraphics.BezierContour contour,
Unity.VectorGraphics.PathProperties pathProps,
Unity.VectorGraphics.VectorUtils.TessellationOptions tessellateOptions,
out Vector2[] vertices,
out ushort[] indices);
```

### Parameters

| Parameter | Description |
| --- | --- |
| contour | The path to tessellate |
| pathProps | The path properties |
| tessellateOptions | The tessellation options |
| vertices | The resulting vertices |
| indices | The resulting triangles |

### Description

Tessellates a path.

The individual line segments generated during tessellation are made out of a set of ordered vertices. It is important
to honor this ordering so joining and and capping connect properly with the existing vertices without generating dupes.
The ordering assumed is as follows:
The last two vertices of a piece must be such that the first is generated at the end with a positive half-thickness
while the second vertex is at the end too but at a negative half-thickness.
No assumptions are enforced for other vertices before the two last vertices.
