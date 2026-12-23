---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rect.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rect.html"
source_sha256: bd9eb8a4fb1c8a1c66ea0469fc5c7c3d0434a006bac7b01f3515b78688f32f63
---

# Rect

struct in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

A 2D Rectangle defined by X and Y position, width and height.

Unity uses a number of 2D coordinate spaces, most of which define X as increasing to the right, and Y increasing upwards.
The one exception is in the GUI and GUILayout classes, where Y increases downwards.  
  
The following examples are illustrated in GUI space, where (0,0) represents the top-left corner and Y increases downwards.  
  
Rectangles can be specified in two different ways. The first is with an [x](Rect-x.md) and [y](Rect-y.md) position and a [width](Rect-width.md) and [height](Rect-height.md):  
  
![](../../StaticFiles/ScriptRefImages/RectXY.svg)  
  
The previous image illustrates a rectangle formed by defining `x` and `y` and then extending `x` by `width` and `y` by `height` to form the rectangle's edges.   
  
The other way is with the X and Y coordinates of each of its edges. These are called [xMin](Rect-xMin.md), [xMax](Rect-xMax.md), [yMin](Rect-yMin.md) and [yMax](Rect-yMax.md):  
  
![](../../StaticFiles/ScriptRefImages/RectXMinYMin.svg)  
  
The previous image illustrates a rectangle formed by defining `xMin`, `xMax`, `yMin` and `yMax` as the extreme points of the rectangle's edges.   
  
Note that although `x` and `y` have the same values as `xMin` and `yMin`, they behave differently when you set them. Setting `x` or `y` changes the position of the rectangle, but preserves its size:  
  
![](../../StaticFiles/ScriptRefImages/RectSetX.svg)  
  
In the previous image a rectangle remains the same size but shifts right when its `x` property increases.  
  
Setting any of `xMin`, `xMax`, `yMin` and `yMax` will resize the rectangle, but preserve the position of the opposite edge:  
  
![](../../StaticFiles/ScriptRefImages/RectSetXMin.svg)  
  
In the previous image, the value of `xMin` increases while `xMax` remains unchanged, which resizes the rectangle by reducing its width.  
  
Additional resources: [GUI Scripting Guide](../Manual/gui-Basics.md), [Camera.rect](Camera-rect.md), [Camera.pixelRect](Camera-pixelRect.md).

### Static Properties

| Property | Description |
| --- | --- |
| [zero](Rect-zero.md) | Shorthand for writing new Rect(0,0,0,0). |

### Properties

| Property | Description |
| --- | --- |
| [center](Rect-center.md) | The position of the center of the rectangle. |
| [height](Rect-height.md) | The height of the rectangle, measured from the Y position. |
| [max](Rect-max.md) | The position of the maximum corner of the rectangle. |
| [min](Rect-min.md) | The position of the minimum corner of the rectangle. |
| [position](Rect-position.md) | The X and Y position of the rectangle. |
| [size](Rect-size.md) | The width and height of the rectangle. |
| [width](Rect-width.md) | The width of the rectangle, measured from the X position. |
| [x](Rect-x.md) | The X coordinate of the rectangle. |
| [xMax](Rect-xMax.md) | The maximum X coordinate of the rectangle. |
| [xMin](Rect-xMin.md) | The minimum X coordinate of the rectangle. |
| [y](Rect-y.md) | The Y coordinate of the rectangle. |
| [yMax](Rect-yMax.md) | The maximum Y coordinate of the rectangle. |
| [yMin](Rect-yMin.md) | The minimum Y coordinate of the rectangle. |

### Constructors

| Constructor | Description |
| --- | --- |
| [Rect](Rect-ctor.md) | Creates a new rectangle. |

### Public Methods

| Method | Description |
| --- | --- |
| [Contains](Rect.Contains.md) | Returns true if the x and y components of point is a point inside this rectangle. If allowInverse is present and true, the width and height of the Rect are allowed to take negative values (ie, the min value is greater than the max), and the test will still work. |
| [Overlaps](Rect.Overlaps.md) | Returns true if the other rectangle overlaps this one. If allowInverse is present and true, the widths and heights of the Rects are allowed to take negative values (ie, the min value is greater than the max), and the test will still work. |
| [Set](Rect.Set.md) | Set components of an existing Rect. |
| [ToString](Rect.ToString.md) | Returns a formatted string for this Rect. |

### Static Methods

| Method | Description |
| --- | --- |
| [MinMaxRect](Rect.MinMaxRect.md) | Creates a rectangle from min/max coordinate values. |
| [NormalizedToPoint](Rect.NormalizedToPoint.md) | Returns a point inside a rectangle, given normalized coordinates. |
| [PointToNormalized](Rect.PointToNormalized.md) | Returns the normalized coordinates corresponding to the point. |

### Operators

| Operator | Description |
| --- | --- |
| [operator ==](Rect-operator_eq.md) | Returns true if the rectangles are the same. |
