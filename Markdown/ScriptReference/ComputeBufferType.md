---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ComputeBufferType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ComputeBufferType.html"
source_sha256: 15b4409ff3602163ee2eae508c321d34fbee782eb682d86c075d61a9aed28e32
---

# ComputeBufferType

enumeration

## Declaration

```csharp

```

### Description

[ComputeBuffer](ComputeBuffer.md) type.

Different types of compute buffers map to different usage and declarations in HLSL shaders. Default type is "structured buffer" (`StructuredBuffer<T>` or `RWStructuredBuffer<T>`).  
  
Additional resources: [ComputeBuffer](ComputeBuffer.md), [ComputeShader](ComputeShader.md), [Material.SetBuffer](Material.SetBuffer.md).

### Properties

| Property | Description |
| --- | --- |
| [Default](ComputeBufferType.Default.md) | Default ComputeBuffer type (structured buffer). |
| [Raw](ComputeBufferType.Raw.md) | Raw ComputeBuffer type (byte address buffer). |
| [Append](ComputeBufferType.Append.md) | Append-consume ComputeBuffer type. |
| [Counter](ComputeBufferType.Counter.md) | ComputeBuffer with a counter. |
| [Constant](ComputeBufferType.Constant.md) | ComputeBuffer that you can use as a constant buffer (uniform buffer). |
| [Structured](ComputeBufferType.Structured.md) | ComputeBuffer that you can use as a structured buffer. |
| [IndirectArguments](ComputeBufferType.IndirectArguments.md) | ComputeBuffer used for Graphics.DrawProceduralIndirect, ComputeShader.DispatchIndirect or Graphics.DrawMeshInstancedIndirect arguments. |
