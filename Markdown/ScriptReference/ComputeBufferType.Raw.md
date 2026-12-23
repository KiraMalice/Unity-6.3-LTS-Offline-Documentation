---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ComputeBufferType.Raw.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ComputeBufferType.Raw.html"
source_sha256: f7aa054d156da327acb18529c722f57ad1a4d6b0c98fe11ce38f69587de7c859
---

# [ComputeBufferType](ComputeBufferType.md).Raw

## Declaration

```csharp

```

### Description

Raw [ComputeBuffer](ComputeBuffer.md) type (byte address buffer).

In HLSL shaders, this maps to `ByteAddressBuffer` or `RWByteAddressBuffer`. Underlying DX11 format for shader access is typeless R32.  
  
See Microsoft's HLSL documentation on [ByteAddressBuffer](https://msdn.microsoft.com/en-us/library/windows/desktop/ff471453.aspx) and [RWByteAddressBuffer](https://msdn.microsoft.com/en-us/library/windows/desktop/ff471475.aspx).  
  
Additional resources: [ComputeBuffer](ComputeBuffer.md), [ComputeShader](ComputeShader.md), [Material.SetBuffer](Material.SetBuffer.md).
