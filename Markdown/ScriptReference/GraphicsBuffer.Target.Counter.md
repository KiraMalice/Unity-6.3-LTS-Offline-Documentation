---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GraphicsBuffer.Target.Counter.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GraphicsBuffer.Target.Counter.html"
source_sha256: c25a8f4cb740b0288cc02b768921d32408f98a809605bb04211a292ac4c337c6
---

# [GraphicsBuffer.Target](GraphicsBuffer.Target.md).Counter

## Declaration

```csharp

```

### Description

GraphicsBuffer with an internal counter.

Adds a "counter" to a `RWStructuredBuffer` and allows using `IncrementCounter` / `DecrementCounter` HLSL functions on it.  
  
When you construct a GraphicsBuffer of this type, the value of `stride` must match the stride of the corresponding StructuredBuffer struct type in your HLSL code. It must also be a multiple of 4, and less than 2048.  
  
See Microsoft's HLSL documentation on [IncrementCounter](https://docs.microsoft.com/en-us/windows/win32/direct3dhlsl/sm5-object-rwstructuredbuffer-incrementcounter) and [DecrementCounter](https://docs.microsoft.com/en-us/windows/win32/direct3dhlsl/sm5-object-rwstructuredbuffer-decrementcounter).  
  
The buffer size value can be copied into another buffer using [GraphicsBuffer.CopyCount](GraphicsBuffer.CopyCount.md), or explicitly reset with [GraphicsBuffer.SetCounterValue](GraphicsBuffer.SetCounterValue.md).  
  
Additional resources: [GraphicsBuffer.SetCounterValue](GraphicsBuffer.SetCounterValue.md), [GraphicsBuffer.CopyCount](GraphicsBuffer.CopyCount.md).
