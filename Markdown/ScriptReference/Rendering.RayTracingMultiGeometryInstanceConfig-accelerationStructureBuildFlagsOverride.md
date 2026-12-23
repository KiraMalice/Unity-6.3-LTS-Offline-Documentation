---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingMultiGeometryInstanceConfig-accelerationStructureBuildFlagsOverride.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingMultiGeometryInstanceConfig-accelerationStructureBuildFlagsOverride.html"
source_sha256: be42cda6004e1be2414f0e0ac1b29cdafbdffcc60b395ce1143f64fb51775107
---

# [RayTracingMultiGeometryInstanceConfig](Rendering.RayTracingMultiGeometryInstanceConfig.md).accelerationStructureBuildFlagsOverride

## Declaration

```csharp
public bool accelerationStructureBuildFlagsOverride;
```

### Description

Whether to override the build flags specified when creating a [RayTracingAccelerationStructure](Rendering.RayTracingAccelerationStructure.md).

If you set this value to `true`, Unity uses [RayTracingMultiGeometryInstanceConfig.accelerationStructureBuildFlags](Rendering.RayTracingMultiGeometryInstanceConfig-accelerationStructureBuildFlags.md) when it builds the acceleration structure for the geometries referenced by the ray tracing instances specified using this configuration.
