---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GL.MultMatrix.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GL.MultMatrix.html"
source_sha256: 5eb1802413bb5a5f475bf5b885d6f31374be69d25a82311a978b89628e600e86
---

# [GL](GL.md).MultMatrix

## Declaration

```csharp
public static void MultMatrix(Matrix4x4 m);
```

### Description

Sets the current model matrix to the one specified.

The model matrix is typically the local-to-world matrix of the object being drawn.  
  
Changing the model, view or projection matrices overrides the current rendering matrices.
It is good practice to save and restore these matrices using [GL.PushMatrix](GL.PushMatrix.md) and [GL.PopMatrix](GL.PopMatrix.md).
