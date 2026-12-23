---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingAABBsInstanceConfig-accelerationStructureBuildFlagsOverride.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingAABBsInstanceConfig-accelerationStructureBuildFlagsOverride.html"
source_sha256: 1b9540e254cb44f76bfb457ed2e2a2c8beb0e2fb644e21ec1858e13a3812b114
---

# [RayTracingAABBsInstanceConfig](Rendering.RayTracingAABBsInstanceConfig.md).accelerationStructureBuildFlagsOverride

## Declaration

```csharp
public bool accelerationStructureBuildFlagsOverride;
```

### Description

Whether to override the build flags specified when creating a [RayTracingAccelerationStructure](Rendering.RayTracingAccelerationStructure.md).

If you set this value to `true`, Unity uses [RayTracingAABBsInstanceConfig.accelerationStructureBuildFlags](Rendering.RayTracingAABBsInstanceConfig-accelerationStructureBuildFlags.md) when it builds the acceleration structure for the geometry referenced by this ray tracing instance.
