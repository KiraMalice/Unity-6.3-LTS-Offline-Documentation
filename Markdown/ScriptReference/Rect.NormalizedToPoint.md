---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rect.NormalizedToPoint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rect.NormalizedToPoint.html"
source_sha256: 1b1ab6e1c5e5c89dc9807ae82ca104e026e88377c253d0140237bc31e5e6618f
---

# [Rect](Rect.md).NormalizedToPoint

## Declaration

```csharp
public static Vector2 NormalizedToPoint(Rect rectangle,
Vector2 normalizedRectCoordinates);
```

### Parameters

| Parameter | Description |
| --- | --- |
| rectangle | Rectangle to get a point inside. |
| normalizedRectCoordinates | Normalized coordinates to get a point for. |

### Description

Returns a point inside a rectangle, given normalized coordinates.

The rectangle has coordinates between zero and one for the x and y axes.
This function will compute the real screen coordinates and return as a `Vector2`.
