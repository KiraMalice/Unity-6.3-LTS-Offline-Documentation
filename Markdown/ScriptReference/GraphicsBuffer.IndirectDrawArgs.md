---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GraphicsBuffer.IndirectDrawArgs.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GraphicsBuffer.IndirectDrawArgs.html"
source_sha256: 6328015523bd32065d7622c81d104d2dae1fa89f673227897ea6f7f3d6e97625
---

# IndirectDrawArgs

struct in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Defines the data layout for non-indexed indirect render calls.

To setup [GraphicsBuffer](GraphicsBuffer.md) for non-indexed indirect rendering, use this struct to define the data layout. The layout can change between platforms, so for improved portability, use this struct instead of defining the data as raw ints.  
  
Additional resources: [Graphics.RenderPrimitivesIndirect](Graphics.RenderPrimitivesIndirect.md).

### Static Properties

| Property | Description |
| --- | --- |
| [size](GraphicsBuffer.IndirectDrawArgs-size.md) | The size of the struct in bytes. |

### Properties

| Property | Description |
| --- | --- |
| [instanceCount](GraphicsBuffer.IndirectDrawArgs-instanceCount.md) | The number of instances to render. |
| [startInstance](GraphicsBuffer.IndirectDrawArgs-startInstance.md) | The first instance to render. |
| [startVertex](GraphicsBuffer.IndirectDrawArgs-startVertex.md) | The first vertex to render. |
| [vertexCountPerInstance](GraphicsBuffer.IndirectDrawArgs-vertexCountPerInstance.md) | The number of vertices per instance. |
