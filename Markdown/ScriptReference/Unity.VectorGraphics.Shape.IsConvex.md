---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.VectorGraphics.Shape.IsConvex.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.VectorGraphics.Shape.IsConvex.html"
source_sha256: 052d785cf72bc377acc660ff59c55f1765287bbc5a27fb2eecd0b3f401fd16fb
---

# [Shape](Unity.VectorGraphics.Shape.md).IsConvex

## Declaration

```csharp
public bool IsConvex;
```

### Description

Whether the specified contours are convex.

Set this to true when you know the shape contours are convex.
This will allow for a faster tessellation process in some circumstances.
