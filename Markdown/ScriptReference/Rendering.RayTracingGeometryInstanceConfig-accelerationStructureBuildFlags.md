---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingGeometryInstanceConfig-accelerationStructureBuildFlags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingGeometryInstanceConfig-accelerationStructureBuildFlags.html"
source_sha256: d293436b31285e4a9ad32a4ef90d7cdc1ec14f8c0e1866b4b8ab7ba351e6909b
---

# [RayTracingGeometryInstanceConfig](Rendering.RayTracingGeometryInstanceConfig.md).accelerationStructureBuildFlags

## Declaration

```csharp
public Rendering.RayTracingAccelerationStructureBuildFlags accelerationStructureBuildFlags;
```

### Description

The flags Unity uses when it builds the acceleration structure for the geometry referenced by this ray tracing instance configuration.

If you set `accelerationStructureBuildFlagsOverride` to `true`, Unity uses these flags and overrides the default build flags specified when creating a [RayTracingAccelerationStructure](Rendering.RayTracingAccelerationStructure.md).
