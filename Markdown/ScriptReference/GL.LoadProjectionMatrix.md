---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GL.LoadProjectionMatrix.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GL.LoadProjectionMatrix.html"
source_sha256: 66db16dd4cc7d457a269cfed49057750249d7329b449e5ab7d9796cd1891c9ad
---

# [GL](GL.md).LoadProjectionMatrix

## Declaration

```csharp
public static void LoadProjectionMatrix(Matrix4x4 mat);
```

### Description

Load an arbitrary matrix to the current projection matrix.

This function overrides current camera's projection parameters, so most often you want
to save and restore projection matrix using [GL.PushMatrix](GL.PushMatrix.md) and [GL.PopMatrix](GL.PopMatrix.md). The model and view matrix remain
unchanged. Beware that the view matrix of the camera typically performs a scaling of -1 along the z axis, which might
have to be taken into account depending on your use case.  
  
The loaded projection matrix is expected to project into the API-agnostic clip volume defined by the following
boundaries:  
**1.** x = -1..1 (left..right)  
**2.** y = -1..1 (bottom..top)  
**3.** z = -1..1 (near..far)  
  
Unity might combine the matrix with an additional transformation to map to the convention of the actual graphics
API. The resulting matrix can be obtained through [GL.GetGPUProjectionMatrix](GL.GetGPUProjectionMatrix.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    Matrix4x4 projMtrx = Matrix4x4.identity;

    void OnPostRender()
    {
        GL.PushMatrix();
        GL.LoadProjectionMatrix(projMtrx);
        // Do your drawing here...
        GL.PopMatrix();
    }
}
```

Additional resources: [GL.LoadOrtho](GL.LoadOrtho.md).
