---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ComputeBufferType.IndirectArguments.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ComputeBufferType.IndirectArguments.html"
source_sha256: c71d0c3b50539358098b56017652571241188cbfaf041708cb95285e3821b480
---

# [ComputeBufferType](ComputeBufferType.md).IndirectArguments

## Declaration

```csharp

```

### Description

[ComputeBuffer](ComputeBuffer.md) used for [Graphics.DrawProceduralIndirect](Graphics.DrawProceduralIndirect.md), [ComputeShader.DispatchIndirect](ComputeShader.DispatchIndirect.md) or [Graphics.DrawMeshInstancedIndirect](Graphics.DrawMeshInstancedIndirect.md) arguments.

Buffer size has to be at least 12 bytes. Underlying DX11 unordered access view format will be R32\_UINT, and shader resource view format will be R32 typeless.  
  
Additional resources: [ComputeBuffer](ComputeBuffer.md), [ComputeShader](ComputeShader.md), [Material.SetBuffer](Material.SetBuffer.md), [ComputeBuffer.CopyCount](ComputeBuffer.CopyCount.md).
