---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GL.TRIANGLES.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GL.TRIANGLES.html"
source_sha256: 30bde6c31afd59b9e4bf53800adfd943e93cf99c774b528fc03f0459edf32005
---

# [GL](GL.md).TRIANGLES

## Declaration

```csharp
public static int TRIANGLES;
```

### Description

Mode for [Begin](GL.Begin.md): draw triangles.

Draws triangles using each set of 3 vertices passed. If you pass 3 vertices, one triangle is drawn, where each vertex becomes one corner of the triangle. If you pass 6 vertices, 2 triangles will be drawn.  
  
To set up the screen for drawing in 2D, use [GL.LoadOrtho](GL.LoadOrtho.md) or [GL.LoadPixelMatrix](GL.LoadPixelMatrix.md).
To set up the screen for drawing in 3D, use [GL.LoadIdentity](GL.LoadIdentity.md) followed by [GL.MultMatrix](GL.MultMatrix.md) with the desired transformation matrix.  
  
Additional resources: [GL.Begin](GL.Begin.md), [GL.End](GL.End.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Draws a triangle that covers the middle of the screen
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
        GL.Begin(GL.TRIANGLES);
        GL.Vertex3(0, 0, 0);
        GL.Vertex3(1, 1, 0);
        GL.Vertex3(0, 1, 0);
        GL.End();
        GL.PopMatrix();
    }
}
```
