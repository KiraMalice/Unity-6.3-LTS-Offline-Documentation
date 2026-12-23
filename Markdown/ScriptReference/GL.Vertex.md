---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GL.Vertex.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GL.Vertex.html"
source_sha256: 4d8d02f69912a231fc000aa5aa44693da73a888440a90ba1e5599cc753c0ae46
---

# [GL](GL.md).Vertex

## Declaration

```csharp
public static void Vertex(Vector3 v);
```

### Description

Submit a vertex.

In OpenGL this matches `glVertex3f(v.x,v.y,v.z)`; on other graphics APIs the same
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
        GL.Vertex(new Vector3(1, 0, 0));
        GL.Vertex(new Vector3(0, 1, 0));
        GL.End();
        GL.PopMatrix();
    }
}
```
