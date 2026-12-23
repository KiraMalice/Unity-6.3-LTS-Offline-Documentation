---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GL.MultiTexCoord2.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GL.MultiTexCoord2.html"
source_sha256: 1620703f50500dcb8f139abf8b6fe5d17db752328d28819375ab0c76c0a93f2e
---

# [GL](GL.md).MultiTexCoord2

## Declaration

```csharp
public static void MultiTexCoord2(int unit,
float x,
float y);
```

### Description

Sets current texture coordinate (x,y) for the actual texture `unit`.

In OpenGL this matches `glMultiTexCoord` for the given texture unit
if multi-texturing is available. On other graphics APIs the same
functionality is emulated.  
  
This function can only be called between [GL.Begin](GL.Begin.md) and [GL.End](GL.End.md) functions.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Changes between two textures assigned to a material
    // When pressed space
    Material mat;
    bool flagTex = true;

    void Update()
    {
        if (Input.GetKeyDown(KeyCode.Space))
        {
            if (flagTex)
            {
                flagTex = false;
            }
            else
            {
                flagTex = true;
            }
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
        mat.SetPass(1);
        GL.LoadOrtho();
        GL.Begin(GL.QUADS);
        if (flagTex)
        {
            GL.MultiTexCoord2(0, 0, 0); // main texture
        }
        else
        {
            GL.MultiTexCoord2(1, 0, 0); // second texture
        }
        GL.Vertex3(0.25f, 0.25f, 0);
        if (flagTex)
        {
            GL.MultiTexCoord2(0, 0, 1);
        }
        else
        {
            GL.MultiTexCoord2(1, 0, 1);
        }
        GL.Vertex3(0.25f, 0.75f, 0);
        if (flagTex)
        {
            GL.MultiTexCoord2(0, 1, 1);
        }
        else
        {
            GL.MultiTexCoord2(1, 1, 1);
        }
        GL.Vertex3(0.75f, 0.75f, 0);
        if (flagTex)
        {
            GL.MultiTexCoord2(0, 1, 0);
        }
        else
        {
            GL.MultiTexCoord2(1, 1, 0);
        }
        GL.Vertex3(0.75f, 0.25f, 0);
        GL.End();
        GL.PopMatrix();
    }
}
```
