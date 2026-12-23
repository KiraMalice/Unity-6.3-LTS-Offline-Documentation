---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/U2D.SpriteShapeUtility.GenerateSpriteShape.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/U2D.SpriteShapeUtility.GenerateSpriteShape.html"
source_sha256: 887fa04e20b4244e1db2209a3b6bf2f669d38f84318aa81952e0921eeee427eb
---

# [SpriteShapeUtility](U2D.SpriteShapeUtility.md).GenerateSpriteShape

## Declaration

```csharp
public static void GenerateSpriteShape(U2D.SpriteShapeRenderer renderer,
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
| renderer | SpriteShapeRenderer to which the generated geometry is fed to. |
| shapeParams | Input parameters for the SpriteShape tessellator. |
| points | A list of control points that describes the shape. |
| metaData | Additional data about the shape's control point. This is useful during tessellation of the shape. |
| sprites | The list of Sprites that could be used for the edges. |
| corners | The list of Sprites that could be used for the corners. |
| angleRange | A parameter that determins how to tessellate each of the edge. |

### Description

Generate a mesh based on input parameters.
