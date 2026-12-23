---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.VectorGraphics.VectorUtils.BuildRectangleContour.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.VectorGraphics.VectorUtils.BuildRectangleContour.html"
source_sha256: ec93eb79e73fffdaff2adb000b91c8b325234e615e6bf7808467e7ee600e2143
---

# [VectorUtils](Unity.VectorGraphics.VectorUtils.md).BuildRectangleContour

## Declaration

```csharp
public static Unity.VectorGraphics.BezierContour BuildRectangleContour(Rect rect,
Vector2 radiusTL,
Vector2 radiusTR,
Vector2 radiusBR,
Vector2 radiusBL);
```

### Parameters

| Parameter | Description |
| --- | --- |
| rect | The rectangle to build the contour from |
| radiusTL | The top-left radius of the rectangle |
| radiusTR | The top-right radius of the rectangle |
| radiusBR | The bottom-right radius of the rectangle |
| radiusBL | The bottom-left radius of the rectangle |

### Returns

**BezierContour**
A BezierContour that follows the rectangle contour

### Description

Builds a BezierContour from a Rectangle.
