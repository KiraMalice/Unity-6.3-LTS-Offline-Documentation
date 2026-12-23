---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.GraphView.RectUtils.IntersectsSegment.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.GraphView.RectUtils.IntersectsSegment.html"
source_sha256: cefa3dc5e86a46ea0e4aeef052598e352bf002dd6135958b628a33b136a0053b
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [RectUtils](Experimental.GraphView.RectUtils.md).IntersectsSegment

## Declaration

```csharp
public static bool IntersectsSegment(Rect rect,
Vector2 p1,
Vector2 p2);
```

### Parameters

| Parameter | Description |
| --- | --- |
| rect | Rectangle to check. |
| p1 | Line segment point 1. |
| p2 | Line segment point 2. |

### Returns

**bool**
True if line segment overlaps rectangle. False otherwise.

### Description

Check if a line segment overlaps a rectangle.
