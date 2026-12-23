---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GraphicsBuffer.Target.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GraphicsBuffer.Target.html"
source_sha256: 588903ac84b6df1a473c508d89dd60d16214a562017e98c66c59b224ac82d2cc
---

# Target

enumeration

## Declaration

```csharp

```

### Description

The intended targets for GraphicsBuffer.

Provide the intended targets ([target](GraphicsBuffer-target.md)) when creating a GraphicsBuffer. For example, pass
[GraphicsBuffer.Target.Index](GraphicsBuffer.Target.Index.md) for a buffer to be usable as a geometry index buffer.  
  
Different platforms and devices might or might not support different targets. Any target values different from [Vertex](GraphicsBuffer.Target.Vertex.md), [Index](GraphicsBuffer.Target.Index.md) or [Constant](GraphicsBuffer.Target.Constant.md) require the compute shader support (see [SystemInfo.supportsComputeShaders](SystemInfo-supportsComputeShaders.md)).  
  
You can combine values in this enum. For example, `GraphicsBuffer.Target.Index | GraphicsBuffer.Target.Raw` creates a buffer that can be used both as an index buffer in a [Graphics.DrawProcedural](Graphics.DrawProcedural.md) call, and as a raw byte address buffer in a compute shader.  
  
DirectX 11 does not allow [Index](GraphicsBuffer.Target.Index.md) or [Vertex](GraphicsBuffer.Target.Vertex.md) buffers to also be [Structured](GraphicsBuffer.Target.Structured.md). For compute shader mesh data access with DirectX 11 compatibility, use [Raw](GraphicsBuffer.Target.Raw.md).  
  
Additional resources: [GraphicsBuffer](GraphicsBuffer.md) class, [GraphicsBuffer constructor](GraphicsBuffer-ctor.md), [Mesh.vertexBufferTarget](Mesh-vertexBufferTarget.md), [Mesh.indexBufferTarget](Mesh-indexBufferTarget.md).

### Properties

| Property | Description |
| --- | --- |
| [Vertex](GraphicsBuffer.Target.Vertex.md) | GraphicsBuffer can be used as a vertex buffer. |
| [Index](GraphicsBuffer.Target.Index.md) | GraphicsBuffer can be used as an index buffer. |
| [CopySource](GraphicsBuffer.Target.CopySource.md) | GraphicsBuffer can be used as a source for CopyBuffer. |
| [CopyDestination](GraphicsBuffer.Target.CopyDestination.md) | GraphicsBuffer can be used as a destination for CopyBuffer. |
| [Structured](GraphicsBuffer.Target.Structured.md) | GraphicsBuffer can be used as a structured buffer. |
| [Raw](GraphicsBuffer.Target.Raw.md) | GraphicsBuffer can be used as a raw byte-address buffer. |
| [Append](GraphicsBuffer.Target.Append.md) | GraphicsBuffer can be used as an append-consume buffer. |
| [Counter](GraphicsBuffer.Target.Counter.md) | GraphicsBuffer with an internal counter. |
| [IndirectArguments](GraphicsBuffer.Target.IndirectArguments.md) | GraphicsBuffer can be used as an indirect argument buffer for indirect draws and dispatches. |
| [Constant](GraphicsBuffer.Target.Constant.md) | GraphicsBuffer can be used as a constant buffer (uniform buffer). |
