---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.VectorGraphics.BezierContour.Closed.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.VectorGraphics.BezierContour.Closed.html"
source_sha256: ddaef12794ecc308cd41b5c968987984347bf5be094d684ad9adb4025b00d340
---

# [BezierContour](Unity.VectorGraphics.BezierContour.md).Closed

## Declaration

```csharp
public bool Closed;
```

### Description

A boolean indicating if the contour should be closed.

When set to true, closed path will connect the last path segment to the first path segment, by using the
last path segment's P1 and P2 as control points.
