---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GL.PushMatrix.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GL.PushMatrix.html"
source_sha256: 7f68d011cbaa19e0493ea2c73fe3dd4d0a147cd17acc894abe3dac292d1eea49
---

# [GL](GL.md).PushMatrix

## Declaration

```csharp
public static void PushMatrix();
```

### Description

Saves the model, view and projection matrices to the top of the matrix stack.

Changing the model, view or projection matrices overrides the current rendering matrices.
It is good practice to save and restore these matrices using [GL.PushMatrix](GL.PushMatrix.md) and [GL.PopMatrix](GL.PopMatrix.md).  
  
Additional resources: [PopMatrix](GL.PopMatrix.md) function.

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
