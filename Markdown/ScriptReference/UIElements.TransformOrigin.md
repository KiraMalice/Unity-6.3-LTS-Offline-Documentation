---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.TransformOrigin.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.TransformOrigin.html"
source_sha256: 8b5b9dbbea6e33f2094f15dcedb2a154c39f3a8d2c1a16305cd59779665571c8
---

# TransformOrigin

struct in
UnityEngine.UIElements

/

Implemented in:[UnityEngine.UIElementsModule](UnityEngine.UIElementsModule.md)

## Declaration

```csharp

```

### Description

Represents the point of origin where the transformations ([Scale](UIElements.Scale.md), [Translate](UIElements.Translate.md), and [Rotate](UIElements.Rotate.md)) are applied.

By default, transform-origin is set in percentages relative to the element's size.
For example, 50% 50% sets the origin to the center of the element.
These percentages are calculated based on the element’s resulting layout size (resolvedStyle.height and resolvedStyle.width).
You can also specify transform-origin in pixels.
The origin is determined based on the local coordinate system of the element, where the top-left corner is considered the origin point (0,0)
regardless of whether you use percentages or pixels.
Negative values and values larger than 100% are valid and move the transform-origin outside the element.

### Constructors

| Constructor | Description |
| --- | --- |
| [TransformOrigin](UIElements.TransformOrigin-ctor.md) |  |

### Static Methods

| Method | Description |
| --- | --- |
| [Initial](UIElements.TransformOrigin.Initial.md) | Returns the initial value for the TransformOrigin property. |
