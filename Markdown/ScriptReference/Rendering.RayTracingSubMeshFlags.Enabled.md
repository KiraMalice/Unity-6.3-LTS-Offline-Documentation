---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingSubMeshFlags.Enabled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingSubMeshFlags.Enabled.html"
source_sha256: e2b53484dbaa7e21f29364bdc1b6315ee1790f7ba2ab331d812b77fac2c69e79
---

# [RayTracingSubMeshFlags](Rendering.RayTracingSubMeshFlags.md).Enabled

## Declaration

```csharp

```

### Description

The sub-mesh is provided as input to a [RayTracingAccelerationStructure](Rendering.RayTracingAccelerationStructure.md) build operation.

Unity does not consider a sub-mesh opaque if this is the only flag it has, and allows the GPU to invoke a user-defined any hit shader when a ray intersects with that sub-mesh. This can potentially impact GPU performance during acceleration structure traversal.
