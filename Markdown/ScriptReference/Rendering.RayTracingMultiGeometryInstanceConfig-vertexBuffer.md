---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingMultiGeometryInstanceConfig-vertexBuffer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingMultiGeometryInstanceConfig-vertexBuffer.html"
source_sha256: c6a2695b8ecf7517d04eb04a680775abf36b73db164f9dd093fd8fbccc56f311
---

# [RayTracingMultiGeometryInstanceConfig](Rendering.RayTracingMultiGeometryInstanceConfig.md).vertexBuffer

## Declaration

```csharp
public GraphicsBuffer vertexBuffer;
```

### Description

The vertex buffer that Unity uses to define geometries used by ray tracing instances.

Define the vertex buffer format by specifiying a list of vertex attributes in [vertexAttributes](Rendering.RayTracingMultiGeometryInstanceConfig-vertexAttributes.md) array.   
  
You can use a common vertex buffer as a pool to define multiple geometries used by ray tracing instances that have different properties (for example different materials).  
  
Specify `GraphicsBuffer.Target.Raw` for the [Target](GraphicsBuffer.Target.md) parameter when creating the vertex buffer from scripts. If the buffer is also used in rasterization then add the `GraphicsBuffer.Target.Vertex` flag.
