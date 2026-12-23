---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CanvasRenderer-hasPopInstruction.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CanvasRenderer-hasPopInstruction.html"
source_sha256: 5c8538109170bc012092364a4d436d168c55fe13cdd0a5b5fa565f8464c0ac31
---

# [CanvasRenderer](CanvasRenderer.md).hasPopInstruction

## Declaration

```csharp
public bool hasPopInstruction;
```

### Description

Enable 'render stack' pop draw call.

When rendering using the hierarchy the renderer can insert a 'pop'. The pop instruction is executed after all children have been rendered. The canvas renderer is rerendered using the configured pop materials.  
  
See: [SetPopMaterial](CanvasRenderer.SetPopMaterial.md) [popMaterialCount](CanvasRenderer-popMaterialCount.md).
