---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingMultiGeometryInstanceConfig-indexBuffer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingMultiGeometryInstanceConfig-indexBuffer.html"
source_sha256: 7f0e8d5756be05f6651a26c679164e4c50bc7d718fa505dc79da60a8d1c2a36a
---

# [RayTracingMultiGeometryInstanceConfig](Rendering.RayTracingMultiGeometryInstanceConfig.md).indexBuffer

## Declaration

```csharp
public GraphicsBuffer indexBuffer;
```

### Description

The index buffer that Unity uses to define geometries used by ray tracing instances.

You can use a common index buffer as a pool to define multiple geometries used by ray tracing instances that have different properties (for example different materials). Use [subGeometries](Rendering.RayTracingMultiGeometryInstanceConfig-subGeometries.md) array to configure index ranges for each geometry.  
  
Specify `GraphicsBuffer.Target.Raw` for the [Target](GraphicsBuffer.Target.md) parameter when you create the index buffer from scripts. If the buffer is also used in rasterization, then add the `GraphicsBuffer.Target.Index` flag.
