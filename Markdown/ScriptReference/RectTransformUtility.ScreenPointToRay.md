---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RectTransformUtility.ScreenPointToRay.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RectTransformUtility.ScreenPointToRay.html"
source_sha256: b61448964d1efdfbec70ecb9fd5f4ea1781713220db614c1a786ef8ed1d1b351
---

# [RectTransformUtility](RectTransformUtility.md).ScreenPointToRay

## Declaration

```csharp
public static Ray ScreenPointToRay(Camera cam,
Vector2 screenPos);
```

### Parameters

| Parameter | Description |
| --- | --- |
| cam | The camera from which the ray originates. (Optional) |
| screenPos | The screen point. |

### Returns

**Ray**
The ray going from camera through the screen point if the camera is given, or from the screen point going forward if no camera is given.

### Description

Transforms a screen space position into a ray.
