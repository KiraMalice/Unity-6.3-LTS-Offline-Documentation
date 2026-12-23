---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.Painter2D.PushClip.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.Painter2D.PushClip.html"
source_sha256: 721a370ddfa7d430f5c986e56081435cc2d67a4f8926b56821bb5b2874a92e36
---

# [Painter2D](UIElements.Painter2D.md).PushClip

## Declaration

```csharp
public void PushClip();
```

### Description

Uses the current path as a clipping region. This region clips subsequent `Fill()` and `Stroke()` operations.

For performance reasons, this only works for Painter2D instances created with "new Painter2D()" to be eventually saved
to a VectorImage using SaveToVectorImage. This will not work with Painter2D attached to a
[MeshGenerationContext](UIElements.MeshGenerationContext.md).
  
  
Note that the clipped shapes will not have antialiased edges since the clipping path is applied by doing a per-triangle
clipping process. Use PopClip() to remove the most recently added clipping region.
