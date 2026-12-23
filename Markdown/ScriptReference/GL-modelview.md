---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GL-modelview.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GL-modelview.html"
source_sha256: e2af08191076864d9fe4c6c211383e1d955401dc14a718de8fecfc22d8da3872
---

# [GL](GL.md).modelview

## Declaration

```csharp
public static Matrix4x4 modelview;
```

### Description

Gets or sets the modelview matrix.

The getter returns the product of the model and view matrices. The setter assigns an
identity to the model matrix and the provided matrix to the view matrix.  
  
Changing the model, view or projection matrices overrides the current rendering matrices.
It is good practice to save and restore these matrices using [GL.PushMatrix](GL.PushMatrix.md) and [GL.PopMatrix](GL.PopMatrix.md).
