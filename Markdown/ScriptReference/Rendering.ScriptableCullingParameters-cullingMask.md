---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ScriptableCullingParameters-cullingMask.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ScriptableCullingParameters-cullingMask.html"
source_sha256: 018dcbfa691e5ff98671e124480f1d0b4742e6adf79fe5e7d0e3cce057525ada
---

# [ScriptableCullingParameters](Rendering.ScriptableCullingParameters.md).cullingMask

## Declaration

```csharp
public uint cullingMask;
```

### Description

The mask for the culling operation.

Unity copies this value from the [Camera.cullingMask](Camera-cullingMask.md) property of the Camera from which you obtained the CullingParameters object. You can override this value before performing the culling operation.  
  
Additional resources: [Camera.cullingMask](Camera-cullingMask.md).
