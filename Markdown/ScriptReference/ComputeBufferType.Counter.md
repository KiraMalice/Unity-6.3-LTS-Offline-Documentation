---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ComputeBufferType.Counter.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ComputeBufferType.Counter.html"
source_sha256: 06c639953e4826ff76bf61baf5be77eba50e76e6470c669d532c01873396386f
---

# [ComputeBufferType](ComputeBufferType.md).Counter

## Declaration

```csharp

```

### Description

[ComputeBuffer](ComputeBuffer.md) with a counter.

Adds a "counter" to a `RWStructuredBuffer` and allows using `IncrementCounter` / `DecrementCounter` HLSL functions on it.  
  
The `stride` passed when constructing the buffer must match structure size, be a multiple of 4 and less than 2048.  
  
See Microsoft's HLSL documentation on [IncrementCounter](https://msdn.microsoft.com/en-us/library/windows/desktop/ff471497.aspx) and [DecrementCounter](https://msdn.microsoft.com/en-us/library/windows/desktop/ff471495.aspx).  
  
The buffer size value can be copied into another buffer using [ComputeBuffer.CopyCount](ComputeBuffer.CopyCount.md), or explicitly reset with [ComputeBuffer.SetCounterValue](ComputeBuffer.SetCounterValue.md).  
  
Additional resources: [ComputeBuffer](ComputeBuffer.md), [ComputeShader](ComputeShader.md), [Material.SetBuffer](Material.SetBuffer.md).
