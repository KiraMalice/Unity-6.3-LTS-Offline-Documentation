---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Renderer-localToWorldMatrix.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Renderer-localToWorldMatrix.html"
source_sha256: ade66ab30a2924500f85e64a8da041c8559dcc2376bf9f62ed0c9c5a582df39a
---

# [Renderer](Renderer.md).localToWorldMatrix

## Declaration

```csharp
public Matrix4x4 localToWorldMatrix;
```

### Description

Matrix that transforms a point from local space into world space (Read Only).

Use this matrix for shader parameters and calculations related to rendering instead of [Transform.localToWorldMatrix](Transform-localToWorldMatrix.md).
The matrix from the Transform component does not take into account features such as static batching which modify a mesh's vertex coordinates.
