---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainTools.BrushTransform.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainTools.BrushTransform.html"
source_sha256: 9466629e23d7c6e10086883fb8ecf5d4f35d5e0d1189115600d4e67b5cb2d857
---

# BrushTransform

struct in
UnityEngine.TerrainTools

/

Implemented in:[UnityEngine.TerrainModule](UnityEngine.TerrainModule.md)

## Declaration

```csharp

```

### Description

Represents a linear 2D transformation between brush UV space and a target XY space (typically this is a Terrain-local object space.)

The BrushTransform represents a rectangular brush, with scale, rotation, and skew.
The brush is assumed to lie in the [0,1] range in brush UV space.  
  
The transform and its inverse are represented as follows:  
`xy = u * BrushTransform.brushU + v * BrushTransform.brushV + BrushTransform.brushOrigin`  
`uv = x * BrushTransform.targetX + y * BrushTransform.targetY + BrushTransform.targetOrigin`

### Properties

| Property | Description |
| --- | --- |
| [brushOrigin](TerrainTools.BrushTransform-brushOrigin.md) | (Read Only) Brush UV origin, in XY space. |
| [brushU](TerrainTools.BrushTransform-brushU.md) | (Read Only) Brush U vector, in XY space. |
| [brushV](TerrainTools.BrushTransform-brushV.md) | (Read Only) Brush V vector, in XY space. |
| [targetOrigin](TerrainTools.BrushTransform-targetOrigin.md) | (Read Only) Target XY origin, in Brush UV space. |
| [targetX](TerrainTools.BrushTransform-targetX.md) | (Read Only) Target X vector, in Brush UV space. |
| [targetY](TerrainTools.BrushTransform-targetY.md) | (Read Only) Target Y vector, in Brush UV space. |

### Constructors

| Constructor | Description |
| --- | --- |
| [BrushTransform](TerrainTools.BrushTransform-ctor.md) | Creates a BrushTransform. |

### Public Methods

| Method | Description |
| --- | --- |
| [FromBrushUV](TerrainTools.BrushTransform.FromBrushUV.md) | Applies the transform to convert a Brush UV coordinate to the target XY space. |
| [GetBrushXYBounds](TerrainTools.BrushTransform.GetBrushXYBounds.md) | Get the axis-aligned bounding rectangle of the brush, in target XY space. |
| [ToBrushUV](TerrainTools.BrushTransform.ToBrushUV.md) | Applies the transform to convert a target XY coordinate to Brush UV space. |

### Static Methods

| Method | Description |
| --- | --- |
| [FromRect](TerrainTools.BrushTransform.FromRect.md) | Creates an axis-aligned BrushTransform from a rectangle. |
