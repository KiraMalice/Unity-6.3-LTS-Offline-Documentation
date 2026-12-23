---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GL.TRIANGLE_STRIP.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GL.TRIANGLE_STRIP.html"
source_sha256: 6337ee38dbcd565f22a00d989e12869dc6c1c0fdec578a2af17f4fb11f325314
---

# [GL](GL.md).TRIANGLE\_STRIP

## Declaration

```csharp
public static int TRIANGLE_STRIP;
```

### Description

Mode for [Begin](GL.Begin.md): draw triangle strip.

Draws triangles between each vertex passed, from the beginning to the end. If you pass five vertices, A, B, C, D and E, three triangles are drawn. The first triangle is drawn between the first 3 vertices. All subsequent triangles use the previous 2 vertices, plus the next additional vertex. In this example, the three drawn triangles will be A, B, C, followed by B, C, D, and finally C, D, E.  
  
To set up the screen for drawing in 2D, use [GL.LoadOrtho](GL.LoadOrtho.md) or [GL.LoadPixelMatrix](GL.LoadPixelMatrix.md).
To set up the screen for drawing in 3D, use [GL.LoadIdentity](GL.LoadIdentity.md) followed by [GL.MultMatrix](GL.MultMatrix.md) with the desired transformation matrix.  
  
Additional resources: [GL.Begin](GL.Begin.md), [GL.End](GL.End.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Draws 2 triangles in the left side of the screen
    // that look like a square

    Material mat;

    void OnPostRender()
    {
        if (!mat)
        {
            Debug.LogError("Please Assign a material on the inspector");
            return;
        }
        GL.PushMatrix();
        mat.SetPass(0);
        GL.LoadOrtho();
        GL.Begin(GL.TRIANGLE_STRIP);
        GL.Color(new Color(0, 0, 0, 1));
        GL.Vertex3(0.25f, 0.5f, 0);
        GL.Vertex3(0, 0.5f, 0);
        GL.Vertex3(0.25f, 0.25f, 0);
        GL.Vertex3(0, 0.25f, 0);
        GL.End();
        GL.PopMatrix();
    }
}
```
