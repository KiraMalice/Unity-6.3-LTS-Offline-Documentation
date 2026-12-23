---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.VectorGraphics.BezierContour.Segments.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.VectorGraphics.BezierContour.Segments.html"
source_sha256: f69ea86788fbb520115ac22a4f66deb68cfcdae4a08dc1e14733ad92a427419d
---

# [BezierContour](Unity.VectorGraphics.BezierContour.md).Segments

## Declaration

```csharp
public BezierPathSegment[] Segments;
```

### Description

An array of every path segments on the contour.

Closed paths should not add a dedicated closing segment. It is implied by the 'closed' property.
