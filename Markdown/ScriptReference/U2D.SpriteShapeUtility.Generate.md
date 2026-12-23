---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/U2D.SpriteShapeUtility.Generate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/U2D.SpriteShapeUtility.Generate.html"
source_sha256: d3800c4563f841ec14b186324e500ae56c60ae498e0537484358f3e5db83992b
---

# [SpriteShapeUtility](U2D.SpriteShapeUtility.md).Generate

## Declaration

```csharp
public static int[] Generate(Mesh mesh,
U2D.SpriteShapeParameters shapeParams,
ShapeControlPoint[] points,
SpriteShapeMetaData[] metaData,
AngleRangeInfo[] angleRange,
Sprite[] sprites,
Sprite[] corners);
```

### Parameters

| Parameter | Description |
| --- | --- |
| mesh | The output mesh. |
| shapeParams | Input parameters for the SpriteShape tessellator. |
| points | A list of control points that describes the shape. |
| metaData | Additional data about the shape's control point. This is useful during tessellation of the shape. |
| sprites | The list of Sprites that could be used for the edges. |
| corners | The list of Sprites that could be used for the corners. |
| angleRange | A parameter that determins how to tessellate each of the edge. |

### Description

Generate a mesh based on input parameters.
