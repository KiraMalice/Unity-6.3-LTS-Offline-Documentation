---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingAccelerationStructure.BuildSettings-buildFlags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingAccelerationStructure.BuildSettings-buildFlags.html"
source_sha256: add3521ddbb7d54fd7ea66aca3b160bc525c9cac1851b3d71c3654314f0fe67f
---

# [RayTracingAccelerationStructure.BuildSettings](Rendering.RayTracingAccelerationStructure.BuildSettings.md).buildFlags

## Declaration

```csharp
public Rendering.RayTracingAccelerationStructureBuildFlags buildFlags;
```

### Description

The [build flags](Rendering.RayTracingAccelerationStructureBuildFlags.md) Unity uses to build a [RayTracingAccelerationStructure](Rendering.RayTracingAccelerationStructure.md).

For acceleration structure implementations that use a two-level hierarchy, for example DirectX Raytracing (DXR), Unity uses these flags to build the top-level acceleration structure (TLAS).  
  
To customize the flags Unity uses to build the bottom-level acceleration structures (BLAS), use [Renderer](Renderer.md) settings or the parameters in the [RayTracingAccelerationStructure.AddInstance](Rendering.RayTracingAccelerationStructure.AddInstance.md) method.
