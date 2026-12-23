---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Renderer-rayTracingAccelerationStructureBuildFlagsOverride.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Renderer-rayTracingAccelerationStructureBuildFlagsOverride.html"
source_sha256: 8e742506f8926cb1e0b187b7d08f6756594ca31cf3295ea4388d793356bd4ac0
---

# [Renderer](Renderer.md).rayTracingAccelerationStructureBuildFlagsOverride

## Declaration

```csharp
public bool rayTracingAccelerationStructureBuildFlagsOverride;
```

### Description

Whether to override the default build flags specified when creating a [RayTracingAccelerationStructure](Rendering.RayTracingAccelerationStructure.md).

If you set this value to `true`, Unity uses [Renderer.rayTracingAccelerationStructureBuildFlags](Renderer-rayTracingAccelerationStructureBuildFlags.md) when it builds the acceleration structure associated with this renderer.  
  
If you set this value to false (default) and if [Renderer.rayTracingMode](Renderer-rayTracingMode.md) is [RayTracingMode.DynamicGeometry](Experimental.Rendering.RayTracingMode.DynamicGeometry.md) then Unity uses [RayTracingAccelerationStructure.Settings.buildFlagsDynamicGeometries](Rendering.RayTracingAccelerationStructure.Settings-buildFlagsDynamicGeometries.md) value as build flags, otherwise [RayTracingAccelerationStructure.Settings.buildFlagsStaticGeometries](Rendering.RayTracingAccelerationStructure.Settings-buildFlagsStaticGeometries.md) is used.  
  
Additional resources: [RayTracingAccelerationStructure.Build](Rendering.RayTracingAccelerationStructure.Build.md), [RayTracingAccelerationStructure.CullInstances](Rendering.RayTracingAccelerationStructure.CullInstances.md), [SystemInfo.supportsRayTracing](SystemInfo-supportsRayTracing.md).
