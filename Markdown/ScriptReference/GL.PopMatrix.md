---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GL.PopMatrix.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GL.PopMatrix.html"
source_sha256: 8177da81d4298e7b30f9134663a19516384ca7ed16fa31915ba572789130dd22
---

# [GL](GL.md).PopMatrix

## Declaration

```csharp
public static void PopMatrix();
```

### Description

Restores the model, view and projection matrices off the top of the matrix stack.

Changing the model, view or projection matrices overrides the current rendering matrices.
It is good practice to save and restore these matrices using [GL.PushMatrix](GL.PushMatrix.md) and [GL.PopMatrix](GL.PopMatrix.md).  
  
Additional resources: [PushMatrix](GL.PushMatrix.md) function.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Draw a yellow line from the botton left to the
    // top right of the screen
    Material mat;

    void OnPostRender()
    {
        if (!mat)
        {
            Debug.LogError("Please Assign a material on the inspector");
            return;
        }
        GL.PushMatrix(); // Save the current state
        mat.SetPass(0);
        GL.LoadPixelMatrix();
        GL.Color(Color.yellow);
        GL.Begin(GL.LINES);
        GL.Vertex3(0, 0, 0);
        GL.Vertex3(Screen.width, Screen.height, 0);
        GL.End();
        GL.PopMatrix(); // Pop changes.
    }
}
```
