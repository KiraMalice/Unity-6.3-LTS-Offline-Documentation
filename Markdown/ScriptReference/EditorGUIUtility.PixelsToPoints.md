---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUIUtility.PixelsToPoints.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUIUtility.PixelsToPoints.html"
source_sha256: 7edafa95b8912aea5c0eb4d86ab70fb3552bcd57fad7df3c7044e85244bd0793
---

# [EditorGUIUtility](EditorGUIUtility.md).PixelsToPoints

### Description

Convert from pixel space to point space.

Use this to convert values from custom content for use in GUI. For instance, you might be rendering a camera to a render texture, and then drawing GUI on top of that. Screen positions from the camera will be in pixel space, and need to be converted to points before being used for your UI.  
  
Additional resources: [PointsToPixels](EditorGUIUtility.PointsToPixels.md), [pixelsPerPoint](EditorGUIUtility-pixelsPerPoint.md).

---

## Declaration

```csharp
public static Vector2 PixelsToPoints(Vector2 position);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | A GUI position in pixel space. |

### Returns

**Vector2**
A vector representing the same position in point space.

### Description

Convert a position from pixel to point space.

---

## Declaration

```csharp
public static Rect PixelsToPoints(Rect rect);
```

### Parameters

| Parameter | Description |
| --- | --- |
| rect | A GUI rect measured in pixels. |

### Returns

**Rect**
A rect representing the same area in points.

### Description

Convert a Rect from pixel space to point space.
