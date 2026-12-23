---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingGeometryInstanceConfig-indexBuffer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingGeometryInstanceConfig-indexBuffer.html"
source_sha256: e66a17e07e54dfc8619d82fd4bffadaf4af4adcbc88b3ec01502a24ad8cd5f10
---

# [RayTracingGeometryInstanceConfig](Rendering.RayTracingGeometryInstanceConfig.md).indexBuffer

## Declaration

```csharp
public GraphicsBuffer indexBuffer;
```

### Description

The index buffer that Unity uses to define the ray tracing geometry instance.

You can use a common index buffer and vertex buffer to define multiple geometry instances with different properties (for example different materials).  
  
Use `GraphicsBuffer.Target.Index | GraphicsBuffer.Target.Raw` for the [Target](GraphicsBuffer.Target.md) parameter when creating the index buffer from scripts.
