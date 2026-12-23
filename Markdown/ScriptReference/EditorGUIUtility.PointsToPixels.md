---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUIUtility.PointsToPixels.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUIUtility.PointsToPixels.html"
source_sha256: cf840391638f161fe220a42b7a2ce4aad2c2b6894c9007ca53109f4f4e972fa6
---

# [EditorGUIUtility](EditorGUIUtility.md).PointsToPixels

### Description

Convert from point space to pixel space.

Use this for determining the resolution and positioning of custom GUI content, such as render textures.  
  
Additional resources: [PixelsToPoints](EditorGUIUtility.PixelsToPoints.md), [pixelsPerPoint](EditorGUIUtility-pixelsPerPoint.md).

---

## Declaration

```csharp
public static Vector2 PointsToPixels(Vector2 position);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | A GUI rect measured in points. |

### Returns

**Vector2**
A rect representing the same area in pixels.

### Description

Convert a Rect from point space to pixel space.

---

## Declaration

```csharp
public static Rect PointsToPixels(Rect rect);
```

### Parameters

| Parameter | Description |
| --- | --- |
| rect | A GUI position in point space. |

### Returns

**Rect**
The same position in pixel space.

### Description

Converts a position from point to pixel space.
