---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GraphicsBuffer.Target.Structured.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GraphicsBuffer.Target.Structured.html"
source_sha256: e5f856c0f89e7df01f7aabea1857c49c9f932fb60b9adcc96e10739c05b0099f
---

# [GraphicsBuffer.Target](GraphicsBuffer.Target.md).Structured

## Declaration

```csharp

```

### Description

GraphicsBuffer can be used as a structured buffer.

In HLSL shaders, this maps to `StructuredBuffer<T>` or `RWStructuredBuffer<T>`.  
  
When you construct a GraphicsBuffer of this type, the value of `stride` must match the stride of the corresponding `StructuredBuffer` struct type in your HLSL code.  
  
The value of `stride` must also be a multiple of 4, and less than 2048.  
  
To meet requirements on some platforms and avoid performance issues, `stride` should be a multiple of 16. Use float4 and float4x4 variables to create a multiple of 16, and put smaller variables inside them. Avoid the use of 'padding' variables to create a multiple of 16, for example using a float3 variable to pad a struct containing a single float, because some data types may be different sizes on different platforms.  
  
If you use a mix of variable sizes, the data layout of a shader's structured buffer may be different depending on the graphics API. This means [ComputeShader.SetBuffer](ComputeShader.SetBuffer.md) or [Material.SetBuffer](Material.SetBuffer.md) might overwrite data or set variables to the wrong values. See [Writing shaders for different graphics APIs](../Manual/SL-PlatformDifferences.md) for more information.  
  
See Microsoft's HLSL documentation on [StructuredBuffer](https://docs.microsoft.com/en-us/windows/win32/direct3dhlsl/sm5-object-structuredbuffer) and [RWStructuredBuffer](https://docs.microsoft.com/en-us/windows/win32/direct3dhlsl/sm5-object-rwstructuredbuffer).  
  
DirectX 11 does not allow [Index](GraphicsBuffer.Target.Index.md) or ::Vertex buffers to also be `Structured`. For compute shader mesh data access with DirectX 11 compatibility, it is best to use [Raw](GraphicsBuffer.Target.Raw.md).  
  
Additional resources: [GraphicsBuffer](GraphicsBuffer.md), [ComputeShader](ComputeShader.md), [Material.SetBuffer](Material.SetBuffer.md).
