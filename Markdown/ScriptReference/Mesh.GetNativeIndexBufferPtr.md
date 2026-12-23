---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh.GetNativeIndexBufferPtr.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh.GetNativeIndexBufferPtr.html"
source_sha256: 37963b8dc5e22c17cc351a691024b24b88551020cfae2284974d13d288538459
---

# [Mesh](Mesh.md).GetNativeIndexBufferPtr

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public IntPtr GetNativeIndexBufferPtr();
```

### Returns

**IntPtr**
Pointer to the underlying graphics API index buffer.

### Description

Retrieves a native (underlying graphics API) pointer to the index buffer.

Use this function to retrieve a pointer/handle corresponding to the Mesh index buffer,
as it is represented in the native graphics API. This can be used to enable
Mesh manipulation from [native code plugins](../Manual/native-plugin-interface.md).  
  
Index buffer data is either 16 or 32 bit per index, depending on [indexFormat](Mesh-indexFormat.md). The layout of the index buffer
otherwise depends on the [MeshTopology](MeshTopology.md) that is used (see [SetIndices](Mesh.SetIndices.md)). The most common case is Meshes composed
of triangle lists, which have index buffers with three indices per triangle.  
  
The type of data returned depends on the underlying graphics API:

- ID3D11Buffer on D3D11
- ID3D12Resource on D3D12
- id<MTLBuffer> on Metal
- buffer "name" (as GLuint) on OpenGL/ES
- internal representation on Vulkan, that should be accessed via IUnityGraphicsVulkan interface

For most use cases (when writing Mesh data from native code), you need to mark the Mesh as "dynamic"
(see [MarkDynamic](Mesh.MarkDynamic.md)) before getting the native buffer pointer. Generally this switches the buffers to be CPU-writable.  
  
Note that calling this function when using multi-threaded rendering will synchronize with the rendering thread (a slow operation), so best practice is to set up necessary buffer pointers only at initialization time.  
  
Additional resources: [Native code plugins](../Manual/native-plugin-interface.md), [GetNativeVertexBufferPtr](Mesh.GetNativeVertexBufferPtr.md), [SetIndices](Mesh.SetIndices.md).
