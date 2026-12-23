---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GraphicsBuffer.Target.Constant.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GraphicsBuffer.Target.Constant.html"
source_sha256: cbdb6d4d7b4e068841ff5bc122674e8e70a6385e1977d963e5ced3d03e9fcb5d
---

# [GraphicsBuffer.Target](GraphicsBuffer.Target.md).Constant

## Declaration

```csharp

```

### Description

GraphicsBuffer can be used as a constant buffer (uniform buffer).

If you use this target, you can use the [GraphicsBuffer](GraphicsBuffer.md) as a parameter to [ComputeShader.SetConstantBuffer](ComputeShader.SetConstantBuffer.md) and [Material.SetConstantBuffer](Material.SetConstantBuffer.md).  
  
If you also need the buffer to be bound as a structured buffer, you must add the [GraphicsBuffer.Target.Structured](GraphicsBuffer.Target.Structured.md) flag. Some renderers (such as DX11) do not support binding buffers as both constant and structured buffers.  
  
The data layout of a shader's constant buffer may be different depending on the graphics API. This means [ComputeShader.SetConstantBuffer](ComputeShader.SetConstantBuffer.md) or [Material.SetConstantBuffer](Material.SetConstantBuffer.md) might overwrite data or set variables to the wrong values. See [Writing shaders for different graphics APIs](../Manual/SL-PlatformDifferences.md) for more information.
