---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RectTransformUtility.ScreenPointToWorldPointInRectangle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RectTransformUtility.ScreenPointToWorldPointInRectangle.html"
source_sha256: a972103ee2e58f76732fc845b42b5a23deb92b4a9fe965de7f0d94cc6b9ca954
---

# [RectTransformUtility](RectTransformUtility.md).ScreenPointToWorldPointInRectangle

## Declaration

```csharp
public static bool ScreenPointToWorldPointInRectangle(RectTransform rect,
Vector2 screenPoint,
Camera cam,
out Vector3 worldPoint);
```

### Parameters

| Parameter | Description |
| --- | --- |
| rect | The RectTransform to find a point inside. |
| screenPoint | Screen space position. |
| cam | The camera associated with the screen space position. |
| worldPoint | Point in world space. |

### Returns

**bool**
Returns true if the plane of the RectTransform is hit, regardless of whether the point is inside the rectangle.

### Description

Transform a screen space point to a position in world space that is on the plane of the given RectTransform.

The cam parameter should be the camera associated with the screen point. For a RectTransform in a Canvas set to Screen Space - Overlay mode, the cam parameter should be null.  
  
When ScreenPointToWorldPointInRectangle is used from within an event handler that provides a PointerEventData object, the correct camera can be obtained by using PointerEventData.enterEventData (for hover functionality) or PointerEventData.pressEventCamera (for click functionality). This will automatically use the correct camera (or null) for the given event.
