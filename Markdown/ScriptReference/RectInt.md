---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RectInt.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RectInt.html"
source_sha256: 18592bc4fa8730df4fffddfd435d51a0d83f587b462ae48d5354579ebc165500
---

# RectInt

struct in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

A 2D Rectangle defined by x, y, width, height with integers.

### Static Properties

| Property | Description |
| --- | --- |
| [zero](RectInt-zero.md) | Shorthand for writing new RectInt(0,0,0,0). |

### Properties

| Property | Description |
| --- | --- |
| [allPositionsWithin](RectInt-allPositionsWithin.md) | A RectInt.PositionCollection that contains all positions within the RectInt. |
| [center](RectInt-center.md) | Center coordinate of the rectangle. |
| [height](RectInt-height.md) | Height of the rectangle. |
| [max](RectInt-max.md) | The upper right corner of the rectangle; which is the maximal position of the rectangle along the x- and y-axes, when it is aligned to both axes. |
| [min](RectInt-min.md) | The lower left corner of the rectangle; which is the minimal position of the rectangle along the x- and y-axes, when it is aligned to both axes. |
| [position](RectInt-position.md) | Returns the position (x, y) of the RectInt. |
| [size](RectInt-size.md) | Returns the width and height of the RectInt. |
| [width](RectInt-width.md) | Width of the rectangle. |
| [x](RectInt-x.md) | Left coordinate of the rectangle. |
| [xMax](RectInt-xMax.md) | The maximum x-coordinate value of the RectInt. This value is exclusive. |
| [xMin](RectInt-xMin.md) | The minimum x-coordinate value of the RectInt. This value is inclusive. |
| [y](RectInt-y.md) | Top coordinate of the rectangle. |
| [yMax](RectInt-yMax.md) | Shows the maximum Y value of the RectInt. |
| [yMin](RectInt-yMin.md) | Show the minimum Y value of the RectInt. |

### Constructors

| Constructor | Description |
| --- | --- |
| [RectInt](RectInt-ctor.md) | Creates a new RectInt. |

### Public Methods

| Method | Description |
| --- | --- |
| [ClampToBounds](RectInt.ClampToBounds.md) | Clamps the position and size of the RectInt to the given bounds. |
| [Contains](RectInt.Contains.md) | Returns true if the given position is within the RectInt. |
| [Equals](RectInt.Equals.md) | Returns true if the given RectInt is equal to this RectInt. |
| [Overlaps](RectInt.Overlaps.md) | RectInts overlap if each RectInt Contains a shared point. |
| [SetMinMax](RectInt.SetMinMax.md) | Sets the bounds to the min and max value of the rect. |
| [ToString](RectInt.ToString.md) | Returns the x, y, width and height of the RectInt. |

### Operators

| Operator | Description |
| --- | --- |
| [operator ==](RectInt-operator_eq.md) | Returns true if the rectangles are the same. |
