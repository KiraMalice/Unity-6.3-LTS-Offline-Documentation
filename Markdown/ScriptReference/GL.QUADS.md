---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GL.QUADS.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GL.QUADS.html"
source_sha256: d401597759d661ee60adc01a9b1c232e6f574c0ecb7592560a52d385e0aba563
---

# [GL](GL.md).QUADS

## Declaration

```csharp
public static int QUADS;
```

### Description

Mode for [Begin](GL.Begin.md): draw quads.

Draws quads using each set of 4 vertices passed. If you pass 4 vertices, one quad is drawn, where each vertex becomes one corner of the quad. If you pass 8 vertices, 2 quads will be drawn.  
  
To set up the screen for drawing in 2D, use [GL.LoadOrtho](GL.LoadOrtho.md) or [GL.LoadPixelMatrix](GL.LoadPixelMatrix.md).
To set up the screen for drawing in 3D, use [GL.LoadIdentity](GL.LoadIdentity.md) followed by [GL.MultMatrix](GL.MultMatrix.md) with the desired transformation matrix.  
  
Additional resources: [GL.Begin](GL.Begin.md), [GL.End](GL.End.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Draw red a rombus on the screen
    // and also draw a small cyan Quad in the left corner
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
        GL.Begin(GL.QUADS);
        GL.Color(Color.red);
        GL.Vertex3(0, 0.5f, 0);
        GL.Vertex3(0.5f, 1, 0);
        GL.Vertex3(1, 0.5f, 0);
        GL.Vertex3(0.5f, 0, 0);

        GL.Color(Color.cyan);
        GL.Vertex3(0, 0, 0);
        GL.Vertex3(0, 0.25f, 0);
        GL.Vertex3(0.25f, 0.25f, 0);
        GL.Vertex3(0.25f, 0, 0);
        GL.End();
        GL.PopMatrix();
    }
}
```
