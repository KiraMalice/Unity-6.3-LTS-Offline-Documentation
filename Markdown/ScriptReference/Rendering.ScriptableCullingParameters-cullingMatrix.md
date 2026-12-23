---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ScriptableCullingParameters-cullingMatrix.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ScriptableCullingParameters-cullingMatrix.html"
source_sha256: a812ddea20e3d618cce71d8eab2fc2d8174856137d4fc83f1ae2b788581a1b99
---

# [ScriptableCullingParameters](Rendering.ScriptableCullingParameters.md).cullingMatrix

## Declaration

```csharp
public Matrix4x4 cullingMatrix;
```

### Description

The matrix for the culling operation.

Unity copies this value from the [Camera.cullingMatrix](Camera-cullingMatrix.md) property of the Camera from which you obtained the CullingParameters object. You can override this value before performing the culling operation.  
  
Additional resources: [Camera.cullingMatrix](Camera-cullingMatrix.md).
