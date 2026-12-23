---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/U2D.SpriteShapeParameters.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/U2D.SpriteShapeParameters.html"
source_sha256: 4bfaf5246545ed5b985eab1a578dc6865dcd1ebd61f1517af8df97f4be9352f5
---

# SpriteShapeParameters

struct in
UnityEngine.U2D

## Declaration

```csharp

```

### Description

Input parameters for the SpriteShape tessellator.

### Properties

| Property | Description |
| --- | --- |
| [adaptiveUV](U2D.SpriteShapeParameters-adaptiveUV.md) | If enabled, the tessellator will adapt the size of the quads based on the height of the edge. |
| [angleThreshold](U2D.SpriteShapeParameters-angleThreshold.md) | The threshold of the angle that indicates whether it is a corner or not. |
| [bevelCutoff](U2D.SpriteShapeParameters-bevelCutoff.md) | The threshold of the angle that decides if it should be tessellated as a curve or a corner. |
| [bevelSize](U2D.SpriteShapeParameters-bevelSize.md) | The radius of the curve to be tessellated. |
| [borderPivot](U2D.SpriteShapeParameters-borderPivot.md) | The local displacement of the Sprite when tessellated. |
| [carpet](U2D.SpriteShapeParameters-carpet.md) | If true, the Shape will be tessellated as a closed form. |
| [fillScale](U2D.SpriteShapeParameters-fillScale.md) | The scale to be used to calculate the UVs of the fill texture. |
| [fillTexture](U2D.SpriteShapeParameters-fillTexture.md) | The texture to be used for the fill of the SpriteShape. |
| [smartSprite](U2D.SpriteShapeParameters-smartSprite.md) | If enabled the tessellator will consider creating corners based on the various input parameters. |
| [splineDetail](U2D.SpriteShapeParameters-splineDetail.md) | The tessellation quality of the input Spline that determines the complexity of the mesh. |
| [spriteBorders](U2D.SpriteShapeParameters-spriteBorders.md) | The borders to be used for calculating the uv of the edges based on the border info found in Sprites. |
| [stretchUV](U2D.SpriteShapeParameters-stretchUV.md) | Stretch the UV mapping for the Fill texture. |
| [transform](U2D.SpriteShapeParameters-transform.md) | The world space transform of the GameObject used for calculating the UVs of the Fill texture. |
