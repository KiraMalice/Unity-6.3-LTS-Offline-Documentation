---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ComputeBufferType.Structured.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ComputeBufferType.Structured.html"
source_sha256: f9c7b4a295e0e655ed0625ff3c1606fc80e08001d7c8b0939c9e43c84bb33732
---

# [ComputeBufferType](ComputeBufferType.md).Structured

## Declaration

```csharp

```

### Description

[ComputeBuffer](ComputeBuffer.md) that you can use as a structured buffer.

This is otherwise identical to [ComputeBufferType.Default](ComputeBufferType.Default.md) except that if any other [ComputeBufferType](ComputeBufferType.md) flags are used, the resulting ComputeBuffer will not be able to be bound as a structured buffer unless [ComputeBufferType.Structured](ComputeBufferType.Structured.md) is explicitly added.  
  
When you construct a ComputeBuffer of this type, the value of `stride` must match the stride of the corresponding `StructuredBuffer` struct type in your HLSL code.  
  
The value of `stride` must also be a multiple of 4, and less than 2048.  
  
To meet requirements on some platforms and avoid performance issues, `stride` should be a multiple of 16. Use float4 and float4x4 variables to create a multiple of 16, and put smaller variables inside them. Avoid the use of 'padding' variables to create a multiple of 16, for example using a float3 variable to pad a struct containing a single float, because some data types may be different sizes on different platforms.  
  
If you use a mix of variable sizes, the data layout of a shader's structured buffer may be different depending on the graphics API. This means [ComputeShader.SetBuffer](ComputeShader.SetBuffer.md) or [Material.SetBuffer](Material.SetBuffer.md) might overwrite data or set variables to the wrong values. See [Writing shaders for different graphics APIs](../Manual/SL-PlatformDifferences.md) for more information.
