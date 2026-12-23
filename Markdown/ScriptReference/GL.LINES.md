---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GL.LINES.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GL.LINES.html"
source_sha256: 13b20f0580f1bef4e95e54e723a5f34d35ca08e231d54fbcb84e61b9024cabde
---

# [GL](GL.md).LINES

## Declaration

```csharp
public static int LINES;
```

### Description

Mode for [Begin](GL.Begin.md): draw lines.

Draws lines between each pair of vertices passed. If you pass four vertices, A, B, C and D, two lines are drawn: one between A and B, and one between C and D.  
  
To set up the screen for drawing in 2D, use [GL.LoadOrtho](GL.LoadOrtho.md) or [GL.LoadPixelMatrix](GL.LoadPixelMatrix.md).
To set up the screen for drawing in 3D, use [GL.LoadIdentity](GL.LoadIdentity.md) followed by [GL.MultMatrix](GL.MultMatrix.md) with the desired transformation matrix.  
  
Additional resources: [GL.Begin](GL.Begin.md), [GL.End](GL.End.md).

```csharp
//Attach this script to a GameObject with a Camera component

using UnityEngine;

public class Example : MonoBehaviour
{
    // Draws a line from "startVertex" var to the curent mouse position.
    public Material mat;
    Vector3 startVertex;
    Vector3 mousePos;

    void Start()
    {
        startVertex = Vector3.zero;
    }

    void Update()
    {
        mousePos = Input.mousePosition;
        // Press space to update startVertex
        if (Input.GetKeyDown(KeyCode.Space))
        {
            startVertex = new Vector3(mousePos.x / Screen.width, mousePos.y / Screen.height, 0);
        }
    }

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
        GL.Color(Color.red);
        GL.Vertex(startVertex);
        GL.Vertex(new Vector3(mousePos.x / Screen.width, mousePos.y / Screen.height, 0));
        GL.End();

        GL.PopMatrix();
    }
}
```
