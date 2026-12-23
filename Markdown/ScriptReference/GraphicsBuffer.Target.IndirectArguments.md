---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GraphicsBuffer.Target.IndirectArguments.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GraphicsBuffer.Target.IndirectArguments.html"
source_sha256: 38f8496de7f1e05391d347193f9eef74eae3ea84f3ff9ff3295ba22b41858b6a
---

# [GraphicsBuffer.Target](GraphicsBuffer.Target.md).IndirectArguments

## Declaration

```csharp

```

### Description

GraphicsBuffer can be used as an indirect argument buffer for indirect draws and dispatches.

Indirect arguments buffers are used for [Graphics.RenderPrimitivesIndirect](Graphics.RenderPrimitivesIndirect.md), [ComputeShader.DispatchIndirect](ComputeShader.DispatchIndirect.md), [RayTracingShader.DispatchIndirect](Rendering.RayTracingShader.DispatchIndirect.md) or [Graphics.RenderMeshIndirect](Graphics.RenderMeshIndirect.md).  
  
The buffer size must be a minimum of 12 bytes. The underlying DirectX 11 unordered access view format will be R32\_UINT, and shader resource view format will be R32 typeless.  
  
Additional resources: [GraphicsBuffer](GraphicsBuffer.md), [ComputeShader](ComputeShader.md), [Material.SetBuffer](Material.SetBuffer.md), [GraphicsBuffer.CopyCount](GraphicsBuffer.CopyCount.md).
