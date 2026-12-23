---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GL.End.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GL.End.html"
source_sha256: 548959e3f0a76b52e75d99e59838d37a2ef6a805cfcaa2d48edf895ec76533b6
---

# [GL](GL.md).End

## Declaration

```csharp
public static void End();
```

### Description

End drawing 3D primitives.

In OpenGL this matches `glEnd`; on other graphics APIs the same
functionality is emulated.  
  
Additional resources: [GL.Begin](GL.Begin.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Draws a Triangle, a Quad and a line
    // with different colors

    Material mat;
    void  OnPostRender()
    {
        if (!mat)
        {
            Debug.LogError("Please Assign a material on the inspector");
            return;
        }
        GL.PushMatrix();
        mat.SetPass(0);
        GL.LoadOrtho();

        GL.Begin(GL.TRIANGLES); // Triangle
        GL.Color(new Color(1, 1, 1, 1));
        GL.Vertex3(0.50f, 0.25f, 0);
        GL.Vertex3(0.25f, 0.25f, 0);
        GL.Vertex3(0.375f, 0.5f, 0);
        GL.End(); // End drawing Triangle

        GL.Begin(GL.QUADS); // Quad
        GL.Color(new Color(0.5f, 0.5f, 0.5f, 1));
        GL.Vertex3(0.5f, 0.5f, 0);
        GL.Vertex3(0.5f, 0.75f, 0);
        GL.Vertex3(0.75f, 0.75f, 0);
        GL.Vertex3(0.75f, 0.5f, 0);
        GL.End(); // End drawing quad

        GL.Begin(GL.LINES); // Line
        GL.Color(new Color(0, 0, 0, 1));
        GL.Vertex3(0, 0, 0);
        GL.Vertex3(0.75f, 0.75f, 0);
        GL.End(); // End drawing Line

        GL.PopMatrix();
    }
}
```
