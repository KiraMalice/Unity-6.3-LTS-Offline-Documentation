---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GL.LoadIdentity.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GL.LoadIdentity.html"
source_sha256: b293dfcc14f79828c65870fb9e598fe8bf1ac11e176f25364afe27e749b1c6aa
---

# [GL](GL.md).LoadIdentity

## Declaration

```csharp
public static void LoadIdentity();
```

### Description

Load an identity into the current model and view matrices.

Changing the model, view or projection matrices overrides the current rendering matrices.
It is good practice to save and restore these matrices using [GL.PushMatrix](GL.PushMatrix.md) and [GL.PopMatrix](GL.PopMatrix.md).  
  
Additional resources: [GL.MultMatrix](GL.MultMatrix.md).
