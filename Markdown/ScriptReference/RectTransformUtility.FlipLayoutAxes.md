---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RectTransformUtility.FlipLayoutAxes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RectTransformUtility.FlipLayoutAxes.html"
source_sha256: 5d9db37e828c4ad80e27ce18861813a37167e352fdb02cc5245bc2ed93d05071
---

# [RectTransformUtility](RectTransformUtility.md).FlipLayoutAxes

## Declaration

```csharp
public static void FlipLayoutAxes(RectTransform rect,
bool keepPositioning,
bool recursive);
```

### Parameters

| Parameter | Description |
| --- | --- |
| rect | The RectTransform to flip. |
| keepPositioning | Flips around the pivot if true. Flips within the parent rect if false. |
| recursive | Flip the children as well? |

### Description

Flips the horizontal and vertical axes of the RectTransform size and alignment, and optionally its children as well.

This swaps the horizontal and vertical axis in the size and alignment of the RectTransform. This can also be thought of as a diagonal flip. Any actual content such as images or text will not be flipped or rotated but may be resized and aligned differently.  
  
An example usage is to instantiate a control designed for alignment along one axis (like a horizontal slider) and flip the axes so the layout becomes suitable for use along the other axis (like a vertical slider).  
  
When used with the recursive argument set to true, the children are always flipped with the keepPositioning option set to false so that they properly follow the flip of the parent.
