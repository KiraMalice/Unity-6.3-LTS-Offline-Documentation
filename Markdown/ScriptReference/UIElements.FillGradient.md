---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.FillGradient.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.FillGradient.html"
source_sha256: 980eea1bb5bb9a005d373afce8c11fc3130073fb8d5eeb80b27be9022b8a04c5
---

# FillGradient

struct in
UnityEngine.UIElements

/

Implemented in:[UnityEngine.UIElementsModule](UnityEngine.UIElementsModule.md)

## Declaration

```csharp

```

### Description

Describes a fill gradient used for rendering filled shapes in [Painter2D](UIElements.Painter2D.md).
The start, end , center, focus, and radius properties are pixel coordinate relative to the painter's coordinate system.

This struct encapsulates the data required to define a gradient fill, including the gradient itself,
the type of gradient (linear or radial), and the parameters that control the direction or focus of the gradient.

### Properties

| Property | Description |
| --- | --- |
| [addressMode](UIElements.FillGradient-addressMode.md) | Specifies how the gradient is sampled when UV coordinates are outside the [0, 1] range. |
| [center](UIElements.FillGradient-center.md) | The center point for a radial gradient. |
| [end](UIElements.FillGradient-end.md) | The end point for a linear gradient. |
| [focus](UIElements.FillGradient-focus.md) | The Focus point for radial gradient. |
| [gradient](UIElements.FillGradient-gradient.md) | The color gradient used for the fill. |
| [gradientType](UIElements.FillGradient-gradientType.md) | The type of gradient to use (linear or radial). |
| [radius](UIElements.FillGradient-radius.md) | The radius for a radial gradient. |
| [start](UIElements.FillGradient-start.md) | The start point for a linear gradient. |

### Static Methods

| Method | Description |
| --- | --- |
| [MakeLinearGradient](UIElements.FillGradient.MakeLinearGradient.md) | Helper method to create a linear gradient fill, using startColor and endColor to define the gradient. |
| [MakeRadialGradient](UIElements.FillGradient.MakeRadialGradient.md) | Helper method to create a radial gradient fill, using startColor and endColor to define the gradient. |
