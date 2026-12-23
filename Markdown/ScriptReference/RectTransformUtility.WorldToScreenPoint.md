---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RectTransformUtility.WorldToScreenPoint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RectTransformUtility.WorldToScreenPoint.html"
source_sha256: b67818b8572e1095cec083cd18d4295c31d0a39dd9f0fd6524ba1c47ac045b30
---

# [RectTransformUtility](RectTransformUtility.md).WorldToScreenPoint

## Declaration

```csharp
public static Vector2 WorldToScreenPoint(Camera cam,
Vector3 worldPoint);
```

### Parameters

| Parameter | Description |
| --- | --- |
| cam | The camera associated with the screen space position. (Optional) |
| worldPoint | Point in world space. |

### Returns

**Vector2**
Returns the screen point.

### Description

Transforms a position in world space into a screen space point.
