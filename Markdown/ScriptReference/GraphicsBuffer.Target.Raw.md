---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GraphicsBuffer.Target.Raw.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GraphicsBuffer.Target.Raw.html"
source_sha256: 8553bc232cfe1f8dc7d72651a78e7c9d3cd4d361d60fee13a3cddca30ebb0c72
---

# [GraphicsBuffer.Target](GraphicsBuffer.Target.md).Raw

## Declaration

```csharp

```

### Description

GraphicsBuffer can be used as a raw byte-address buffer.

In HLSL shaders, this maps to `ByteAddressBuffer` or `RWByteAddressBuffer`. The underlying DirectX 11 format for
shader access is typeless R32.  
  
See Microsoft's HLSL documentation on [ByteAddressBuffer](https://docs.microsoft.com/en-us/windows/win32/direct3dhlsl/sm5-object-byteaddressbuffer) and [RWByteAddressBuffer](https://docs.microsoft.com/en-us/windows/win32/direct3dhlsl/sm5-object-rwbyteaddressbuffer).  
  
Additional resources: [GraphicsBuffer](GraphicsBuffer.md), [ComputeShader](ComputeShader.md), [Material.SetBuffer](Material.SetBuffer.md), [Mesh.vertexBufferTarget](Mesh-vertexBufferTarget.md), [Mesh.indexBufferTarget](Mesh-indexBufferTarget.md).
