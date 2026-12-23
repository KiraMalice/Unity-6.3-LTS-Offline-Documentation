---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingSubMeshFlags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingSubMeshFlags.html"
source_sha256: 1088a7977f94a5a969f02394542a0a2c10cd2c6bc7884e25a9b12911e3e6436e
---

# RayTracingSubMeshFlags

enumeration

## Declaration

```csharp

```

### Description

Flags that determine how rays intersect the geometry for each submesh relative to Material type during ray tracing.

When [RayTracingAccelerationStructure.AddInstance](Rendering.RayTracingAccelerationStructure.AddInstance.md) is called, a Renderer can be passed as argument. The Renderer's Mesh can have one or more sub-meshes. Use these flags to determine the behavior of individual sub-meshes when building an acceleration structure or when performing ray tracing.  
  
Additional resources: [RayTracingAccelerationStructure](Rendering.RayTracingAccelerationStructure.md), [MeshFilter.sharedMesh](MeshFilter-sharedMesh.md), [Mesh.subMeshCount](Mesh-subMeshCount.md).

### Properties

| Property | Description |
| --- | --- |
| [Disabled](Rendering.RayTracingSubMeshFlags.Disabled.md) | Unity skips the sub-mesh when building a RayTracingAccelerationStructure. As a result, rays cast using TraceRay HLSL function will never intersect the sub-mesh. |
| [Enabled](Rendering.RayTracingSubMeshFlags.Enabled.md) | The sub-mesh is provided as input to a RayTracingAccelerationStructure build operation. |
| [ClosestHitOnly](Rendering.RayTracingSubMeshFlags.ClosestHitOnly.md) | Unity considers this geometry opaque. This geometry responds to ray intersections as if it does not have an any hit shader. |
| [UniqueAnyHitCalls](Rendering.RayTracingSubMeshFlags.UniqueAnyHitCalls.md) | Enable this flag to guarantee that the GPU only invokes the any hit shader once for each ray-triangle pair. |
