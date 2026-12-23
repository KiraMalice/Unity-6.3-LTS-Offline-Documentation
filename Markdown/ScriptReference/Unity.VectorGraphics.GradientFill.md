---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.VectorGraphics.GradientFill.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.VectorGraphics.GradientFill.html"
source_sha256: 1e9fc851386db4ad441ffa90bd09c273e52574f0f84edbdac4677f0d16fd2d0f
---

# GradientFill

class in
Unity.VectorGraphics

  

Implements interfaces:[IFill](Unity.VectorGraphics.IFill.md)

## Declaration

```csharp

```

### Description

Fills a shape with a gradient.

Size of the fill is always assumed to cover the entire element's bounding box.
Radial fills are centered in the element's bounding box. Its radii are half the bounding box dimensions in each direction.
Linear fills start from the left edge to the right edge of the element's bounding box.
  
  
For more information, refer to [work with vector graphics](../Manual/ui-systems/work-with-vector-graphics.md).

### Properties

| Property | Description |
| --- | --- |
| [Addressing](Unity.VectorGraphics.GradientFill.Addressing.md) | The adressing mode (wrap, clamp or mirror) of this fill. |
| [Mode](Unity.VectorGraphics.GradientFill.Mode.md) | The filling method (non-zero or even-odd) of the fill. |
| [Opacity](Unity.VectorGraphics.GradientFill.Opacity.md) | The opacity of the fill. |
| [RadialFocus](Unity.VectorGraphics.GradientFill.RadialFocus.md) | A position within the unit circle (-1,1) where 0 falls in the middle of the fill. |
| [Stops](Unity.VectorGraphics.GradientFill.Stops.md) | An array of stops defining the gradient colors. |
| [Type](Unity.VectorGraphics.GradientFill.Type.md) | The fill type (linear or gradient). |
