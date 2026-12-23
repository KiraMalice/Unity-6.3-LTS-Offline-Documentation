---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingGeometryInstanceConfig-vertexBuffer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingGeometryInstanceConfig-vertexBuffer.html"
source_sha256: 6d0fdaabb1e0a7022026872487f14f8cf668cab6fd5890e9b17bd30f6fb8a9c7
---

# [RayTracingGeometryInstanceConfig](Rendering.RayTracingGeometryInstanceConfig.md).vertexBuffer

## Declaration

```csharp
public GraphicsBuffer vertexBuffer;
```

### Description

The vertex buffer that Unity uses to define the ray tracing geometry instance.

Define the vertex buffer format by specifiying a list of vertex attributes in [vertexAttributes](Rendering.RayTracingGeometryInstanceConfig-vertexAttributes.md) array.   
  
You can use a common vertex buffer and index buffer to define multiple geometry instances with different properties (for example different materials).  
  
Use `GraphicsBuffer.Target.Vertex | GraphicsBuffer.Target.Raw` for the [Target](GraphicsBuffer.Target.md) parameter when creating the vertex buffer from scripts.
