---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingAABBsInstanceConfig-accelerationStructureBuildFlags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingAABBsInstanceConfig-accelerationStructureBuildFlags.html"
source_sha256: 002cf6eac1c674027bbfce2db1d79899567bb4ac76bf5d3e1cb2554d05c754bc
---

# [RayTracingAABBsInstanceConfig](Rendering.RayTracingAABBsInstanceConfig.md).accelerationStructureBuildFlags

## Declaration

```csharp
public Rendering.RayTracingAccelerationStructureBuildFlags accelerationStructureBuildFlags;
```

### Description

The flags Unity uses when it builds the acceleration structure for the geometry referenced by this ray tracing instance configuration.

If you set `accelerationStructureBuildFlagsOverride` to `true`, Unity uses these flags and overrides the default build flags specified when creating a [RayTracingAccelerationStructure](Rendering.RayTracingAccelerationStructure.md).
