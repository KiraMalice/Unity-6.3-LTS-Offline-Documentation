---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingGeometryInstanceConfig-accelerationStructureBuildFlagsOverride.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingGeometryInstanceConfig-accelerationStructureBuildFlagsOverride.html"
source_sha256: f3a1e7f9790c1c2f440495ffb40bf7d477808102c06691913d3dd30d1704dd9a
---

# [RayTracingGeometryInstanceConfig](Rendering.RayTracingGeometryInstanceConfig.md).accelerationStructureBuildFlagsOverride

## Declaration

```csharp
public bool accelerationStructureBuildFlagsOverride;
```

### Description

Whether to override the build flags specified when creating a [RayTracingAccelerationStructure](Rendering.RayTracingAccelerationStructure.md).

If you set this value to `true`, Unity uses [RayTracingGeometryInstanceConfig.accelerationStructureBuildFlags](Rendering.RayTracingGeometryInstanceConfig-accelerationStructureBuildFlags.md) when it builds the acceleration structure for the geometry referenced by this ray tracing instance.
