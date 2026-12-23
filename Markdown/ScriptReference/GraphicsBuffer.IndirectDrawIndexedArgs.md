---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GraphicsBuffer.IndirectDrawIndexedArgs.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GraphicsBuffer.IndirectDrawIndexedArgs.html"
source_sha256: fbd6c03e3825d0ddd1f8f0bcaf268aa2b42083ccdd22c9c7e415b8140f2c1ce8
---

# IndirectDrawIndexedArgs

struct in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Defines the data layout for indexed indirect render calls.

To setup [GraphicsBuffer](GraphicsBuffer.md) for indexed indirect rendering, use this struct to define the data layout. The layout can change between platforms, so to improve portability, use this struct instead of defining the data as raw ints.  
  
Additional resources: [Graphics.RenderMeshIndirect](Graphics.RenderMeshIndirect.md), [Graphics.RenderPrimitivesIndexedIndirect](Graphics.RenderPrimitivesIndexedIndirect.md).

### Static Properties

| Property | Description |
| --- | --- |
| [size](GraphicsBuffer.IndirectDrawIndexedArgs-size.md) | The size of the struct in bytes. |

### Properties

| Property | Description |
| --- | --- |
| [baseVertexIndex](GraphicsBuffer.IndirectDrawIndexedArgs-baseVertexIndex.md) | The index to add to values fetched from the index buffer. |
| [indexCountPerInstance](GraphicsBuffer.IndirectDrawIndexedArgs-indexCountPerInstance.md) | The number of vertex indices per instance. |
| [instanceCount](GraphicsBuffer.IndirectDrawIndexedArgs-instanceCount.md) | The number of instances to render. |
| [startIndex](GraphicsBuffer.IndirectDrawIndexedArgs-startIndex.md) | The first index to use in the index buffer of the rendering call. |
| [startInstance](GraphicsBuffer.IndirectDrawIndexedArgs-startInstance.md) | The first instance to render. |
