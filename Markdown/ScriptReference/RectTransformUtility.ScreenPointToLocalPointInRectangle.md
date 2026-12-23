---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RectTransformUtility.ScreenPointToLocalPointInRectangle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RectTransformUtility.ScreenPointToLocalPointInRectangle.html"
source_sha256: 6816824e5bb682ebd7c983d9237b09ba0f92c46e7b30e832b7126c76172dc107
---

# [RectTransformUtility](RectTransformUtility.md).ScreenPointToLocalPointInRectangle

## Declaration

```csharp
public static bool ScreenPointToLocalPointInRectangle(RectTransform rect,
Vector2 screenPoint,
Camera cam,
out Vector2 localPoint);
```

### Parameters

| Parameter | Description |
| --- | --- |
| rect | The RectTransform to find a point inside. |
| screenPoint | Screen space position. |
| cam | The camera associated with the screen space position. |
| localPoint | Point in local space of the rect transform. |

### Returns

**bool**
Returns true if the plane of the RectTransform is hit, regardless of whether the point is inside the rectangle.

### Description

Transform a screen space point to a position in the local space of a RectTransform that is on the plane of its rectangle.

The cam parameter should be the camera associated with the screen point. For a RectTransform in a Canvas set to Screen Space - Overlay mode, the cam parameter should be null.  
  
When ScreenPointToLocalPointInRectangle is used from within an event handler that provides a PointerEventData object, the correct camera can be obtained by using PointerEventData.enterEventData (for hover functionality) or PointerEventData.pressEventCamera (for click functionality). This will automatically use the correct camera (or null) for the given event.
