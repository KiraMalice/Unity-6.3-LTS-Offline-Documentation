---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingMeshInstanceConfig-mesh.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingMeshInstanceConfig-mesh.html"
source_sha256: 9135e12bfc84111e8acdc783afac8f587b27f41b35dc7ff3318e7db9795916b8
---

# [RayTracingMeshInstanceConfig](Rendering.RayTracingMeshInstanceConfig.md).mesh

## Declaration

```csharp
public Mesh mesh;
```

### Description

The [mesh](Mesh.md) to add to a [RayTracingAccelerationStructure](Rendering.RayTracingAccelerationStructure.md).

If the mesh is destroyed then Unity automatically removes all ray tracing instances that were using the mesh from the [RayTracingAccelerationStructure](Rendering.RayTracingAccelerationStructure.md).  
  
Unity only ray traces triangle-based geometries. It does not ray trace other [MeshTopology](MeshTopology.md) types.
