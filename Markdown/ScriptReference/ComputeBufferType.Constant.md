---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ComputeBufferType.Constant.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ComputeBufferType.Constant.html"
source_sha256: 954489b70668aae1a8f24cdb5bac2e98d1ad6861b0b790ceaf15d544a4d89420
---

# [ComputeBufferType](ComputeBufferType.md).Constant

## Declaration

```csharp

```

### Description

[ComputeBuffer](ComputeBuffer.md) that you can use as a constant buffer (uniform buffer).

If you use this flag, you can use the [ComputeBuffer](ComputeBuffer.md) as a parameter to [ComputeShader.SetConstantBuffer](ComputeShader.SetConstantBuffer.md) and [Material.SetConstantBuffer](Material.SetConstantBuffer.md). If you also need the buffer to be bound as a structured buffer, you must add the ComputeBufferType.StructuredBuffer flag. Some renderers (such as DX11) do not support binding buffers as both constant and structured buffers.  
  
 The data layout of a shader's constant buffer may be different depending on the graphics API. This means [ComputeShader.SetConstantBuffer](ComputeShader.SetConstantBuffer.md) or [Material.SetConstantBuffer](Material.SetConstantBuffer.md) might overwrite data or set variables to the wrong values. See [Writing shaders for different graphics APIs](../Manual/SL-PlatformDifferences.md) for more information.
