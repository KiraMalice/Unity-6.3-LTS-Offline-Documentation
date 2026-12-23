---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ComputeBufferType.Append.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ComputeBufferType.Append.html"
source_sha256: 8acf1aff96b6169285e80dc13f6712fb9b85131809ab71d45d2f44b58e8964e0
---

# [ComputeBufferType](ComputeBufferType.md).Append

## Declaration

```csharp

```

### Description

Append-consume [ComputeBuffer](ComputeBuffer.md) type.

Allows a buffer to be treated like a stack in compute shaders. Maps to `AppendStructuredBuffer<T>` or `ConsumeStructuredBuffer<T>` in HLSL.  
  
The `stride` passed when constructing the buffer must match structure size, be a multiple of 4 and less than 2048.  
  
See Microsoft's HLSL documentation on [AppendStructuredBuffer](https://learn.microsoft.com/en-gb/windows/win32/direct3dhlsl/sm5-object-appendstructuredbuffer) and [ConsumeStructuredBuffer](https://learn.microsoft.com/en-gb/windows/win32/direct3dhlsl/sm5-object-consumestructuredbuffer).  
  
The buffer size value can be copied into another buffer using [ComputeBuffer.CopyCount](ComputeBuffer.CopyCount.md), or explicitly reset with [ComputeBuffer.SetCounterValue](ComputeBuffer.SetCounterValue.md).  
  
Additional resources: [ComputeBuffer](ComputeBuffer.md), [ComputeShader](ComputeShader.md), [Material.SetBuffer](Material.SetBuffer.md).
