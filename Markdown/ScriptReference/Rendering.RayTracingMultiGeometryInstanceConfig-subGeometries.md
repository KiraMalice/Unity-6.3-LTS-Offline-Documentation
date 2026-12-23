---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingMultiGeometryInstanceConfig-subGeometries.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingMultiGeometryInstanceConfig-subGeometries.html"
source_sha256: dc97d169eaf6716fb5addbaef161f60d762a42a3cbd41e1f799a6f7a7d3ec882
---

# [RayTracingMultiGeometryInstanceConfig](Rendering.RayTracingMultiGeometryInstanceConfig.md).subGeometries

## Declaration

```csharp
public RayTracingSubGeometryDesc[] subGeometries;
```

### Description

The geometry configurations the ray tracing instances use.

Refer to the [RayTracingAccelerationStructure.AddInstancesIndirect](Rendering.RayTracingAccelerationStructure.AddInstancesIndirect.md) method for additional information regarding how to specify ray tracing instance data that reference geometry entries from this array.  
  
The entries in the array contain data that reference the [vertexBuffer](Rendering.RayTracingMultiGeometryInstanceConfig-vertexBuffer.md) and [indexBuffer](Rendering.RayTracingMultiGeometryInstanceConfig-indexBuffer.md) GraphicsBuffers.  
  
Additional resources: [RayTracingSubGeometryDesc](Rendering.RayTracingSubGeometryDesc.md).
