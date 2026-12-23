---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GL.Vertex3.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GL.Vertex3.html"
source_sha256: 351e5581310b7cc8c19c17408b58b6d3908e482ffa0928829125e27d514faa92
---

# [GL](GL.md).Vertex3

## Declaration

```csharp
public static void Vertex3(float x,
float y,
float z);
```

### Description

Submit a vertex.

In OpenGL this matches `glVertex3f(x,y,z)`; on other graphics APIs the same
functionality is emulated.  
  
This function can only be called between [GL.Begin](GL.Begin.md) and [GL.End](GL.End.md) functions.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Draws a line from the bottom right
    // to the top left of the Screen
    // Using GL.Vertex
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
        GL.Begin(GL.LINES);
        GL.Vertex3(0, 0, 0);
        GL.Vertex3(1, 1, 0);
        GL.End();
        GL.PopMatrix();
    }
}
```
