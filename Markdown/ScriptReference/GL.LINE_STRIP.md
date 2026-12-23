---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GL.LINE_STRIP.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GL.LINE_STRIP.html"
source_sha256: 2067eff87330bb4f2dd59582311de3da05453f2159e277217de096ff79c18a24
---

# [GL](GL.md).LINE\_STRIP

## Declaration

```csharp
public static int LINE_STRIP;
```

### Description

Mode for [Begin](GL.Begin.md): draw line strip.

Draws lines between each vertex passed, from the beginning to the end. If you pass three vertices, A, B and C, two lines are drawn: one between A and B, and one between B and C.  
  
To set up the screen for drawing in 2D, use [GL.LoadOrtho](GL.LoadOrtho.md) or [GL.LoadPixelMatrix](GL.LoadPixelMatrix.md).
To set up the screen for drawing in 3D, use [GL.LoadIdentity](GL.LoadIdentity.md) followed by [GL.MultMatrix](GL.MultMatrix.md) with the desired transformation matrix.  
  
Additional resources: [GL.Begin](GL.Begin.md), [GL.End](GL.End.md).
