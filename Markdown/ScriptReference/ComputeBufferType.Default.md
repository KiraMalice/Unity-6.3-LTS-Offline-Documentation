---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ComputeBufferType.Default.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ComputeBufferType.Default.html"
source_sha256: b8a6b2402deda862058ee6eaa87b9bb56760b6a8e3dd21057407ed5849a00ec0
---

# [ComputeBufferType](ComputeBufferType.md).Default

## Declaration

```csharp

```

### Description

Default [ComputeBuffer](ComputeBuffer.md) type (structured buffer).

In HLSL shaders, this maps to `StructuredBuffer<T>` or `RWStructuredBuffer<T>`.  
  
When you construct a ComputeBuffer of this type, the value of `stride` must match the stride of the corresponding `StructuredBuffer` struct type in your HLSL code.  
  
The value of `stride` must also be a multiple of 4, and less than 2048.  
  
To meet requirements on some platforms and avoid performance issues, `stride` should be a multiple of 16. Use float4 and float4x4 variables to create a multiple of 16, and put smaller variables inside them. Avoid the use of 'padding' variables to create a multiple of 16, for example using a float3 variable to pad a struct containing a single float, because some data types may be different sizes on different platforms.  
  
If you use a mix of variable sizes, the data layout of a shader's structured buffer may be different depending on the graphics API. This means [ComputeShader.SetBuffer](ComputeShader.SetBuffer.md) or [Material.SetBuffer](Material.SetBuffer.md) might overwrite data or set variables to the wrong values. See [Writing shaders for different graphics APIs](../Manual/SL-PlatformDifferences.md) for more information.  
  
See Microsoft's HLSL documentation on [StructuredBuffer](https://msdn.microsoft.com/en-us/library/windows/desktop/ff471514.aspx) and [RWStructuredBuffer](https://msdn.microsoft.com/en-us/library/windows/desktop/ff471494.aspx).  
  
Additional resources: [ComputeBuffer](ComputeBuffer.md), [ComputeShader](ComputeShader.md), [Material.SetBuffer](Material.SetBuffer.md).
