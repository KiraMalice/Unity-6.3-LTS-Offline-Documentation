---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Renderer-rayTracingAccelerationStructureBuildFlags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Renderer-rayTracingAccelerationStructureBuildFlags.html"
source_sha256: 3e520675c0f81e396e53eb54b58748463779bb02e75d567fda6f86ab45997150
---

# [Renderer](Renderer.md).rayTracingAccelerationStructureBuildFlags

## Declaration

```csharp
public Rendering.RayTracingAccelerationStructureBuildFlags rayTracingAccelerationStructureBuildFlags;
```

### Description

The flags Unity uses when it builds acceleration structures associated with geometry used by renderers.

If you set [Renderer.rayTracingAccelerationStructureBuildFlagsOverride](Renderer-rayTracingAccelerationStructureBuildFlagsOverride.md) to `true`, Unity uses these flags and overrides the default build flags specified when creating a [RayTracingAccelerationStructure](Rendering.RayTracingAccelerationStructure.md).  
  
Additional resources: [RayTracingAccelerationStructure.Build](Rendering.RayTracingAccelerationStructure.Build.md), [RayTracingAccelerationStructure.CullInstances](Rendering.RayTracingAccelerationStructure.CullInstances.md), [SystemInfo.supportsRayTracing](SystemInfo-supportsRayTracing.md).
