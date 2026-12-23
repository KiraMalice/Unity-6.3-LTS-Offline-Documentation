---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BoundsInt.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BoundsInt.html"
source_sha256: 3526749e545731c1a568cf697df60687511c23907455a6b2479b75a082f44c44
---

# BoundsInt

struct in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Represents an axis aligned bounding box with all values as integers.

An axis-aligned bounding box, or AABB for short, is a box aligned with coordinate axes and fully enclosing
some object. As the box is never rotated with respect to the axes, it can be defined by [min](BoundsInt-min.md) and [max](BoundsInt-max.md) points.

### Properties

| Property | Description |
| --- | --- |
| [allPositionsWithin](BoundsInt-allPositionsWithin.md) | A BoundsInt.PositionCollection that contains all positions within the BoundsInt. |
| [center](BoundsInt-center.md) | The center of the bounding box. |
| [max](BoundsInt-max.md) | The maximal point of the box. |
| [min](BoundsInt-min.md) | The minimal point of the box. |
| [position](BoundsInt-position.md) | The position of the bounding box. |
| [size](BoundsInt-size.md) | The total size of the box. |
| [x](BoundsInt-x.md) | X value of the minimal point of the box. |
| [xMax](BoundsInt-xMax.md) | The maximal x point of the box. |
| [xMin](BoundsInt-xMin.md) | The minimal x point of the box. |
| [y](BoundsInt-y.md) | Y value of the minimal point of the box. |
| [yMax](BoundsInt-yMax.md) | The maximal y point of the box. |
| [yMin](BoundsInt-yMin.md) | The minimal y point of the box. |
| [z](BoundsInt-z.md) | Z value of the minimal point of the box. |
| [zMax](BoundsInt-zMax.md) | The maximal z point of the box. |
| [zMin](BoundsInt-zMin.md) | The minimal z point of the box. |

### Public Methods

| Method | Description |
| --- | --- |
| [ClampToBounds](BoundsInt.ClampToBounds.md) | Clamps the position and size of this bounding box to the given bounds. |
| [Contains](BoundsInt.Contains.md) | Is point contained in the bounding box? |
| [SetMinMax](BoundsInt.SetMinMax.md) | Sets the bounds to the min and max value of the box. |
| [ToString](BoundsInt.ToString.md) | Returns a formatted string for the bounds. |
