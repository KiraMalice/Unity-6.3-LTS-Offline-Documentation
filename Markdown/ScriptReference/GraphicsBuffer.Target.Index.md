---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GraphicsBuffer.Target.Index.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GraphicsBuffer.Target.Index.html"
source_sha256: c1d5b112d67bd42ad3f294e862ebbc21473d88c95882cf46cd987931fdd9c654
---

# [GraphicsBuffer.Target](GraphicsBuffer.Target.md).Index

## Declaration

```csharp

```

### Description

GraphicsBuffer can be used as an index buffer.

Allows a buffer to be used as an index buffer for [Graphics.DrawProcedural](Graphics.DrawProcedural.md) and similar low level drawing APIs.  
  
When you construct a GraphicsBuffer of this type, the value of `stride` must be either 2 (16-bit indices) or 4 (32-bit indices).  
  
DirectX 11 does not allow `Index` buffers to also be [Structured](GraphicsBuffer.Target.Structured.md). For compute shader mesh data access with DirectX 11 compatibility, it is best to use [Raw](GraphicsBuffer.Target.Raw.md).  
  
Additional resources: [Graphics.RenderPrimitivesIndexed](Graphics.RenderPrimitivesIndexed.md), [Graphics.RenderPrimitivesIndexedIndirect](Graphics.RenderPrimitivesIndexedIndirect.md), [CommandBuffer.DrawProcedural](Rendering.CommandBuffer.DrawProcedural.md), [CommandBuffer.DrawProceduralIndirect](Rendering.CommandBuffer.DrawProceduralIndirect.md),
[Mesh.indexBufferTarget](Mesh-indexBufferTarget.md), [Mesh.GetIndexBuffer](Mesh.GetIndexBuffer.md).
