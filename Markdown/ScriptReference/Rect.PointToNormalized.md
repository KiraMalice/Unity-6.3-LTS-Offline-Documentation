---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rect.PointToNormalized.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rect.PointToNormalized.html"
source_sha256: 7b1f803358d2fdfb38d82d6dda6036c1d1ef962869f7b18d31913294be1a4f61
---

# [Rect](Rect.md).PointToNormalized

## Declaration

```csharp
public static Vector2 PointToNormalized(Rect rectangle,
Vector2 point);
```

### Parameters

| Parameter | Description |
| --- | --- |
| rectangle | Rectangle to get normalized coordinates inside. |
| point | A point inside the rectangle to get normalized coordinates for. |

### Description

Returns the normalized coordinates corresponding to the point.

The returned Vector2 is in the range 0 to 1 with values more 1 or less than zero clamped.
