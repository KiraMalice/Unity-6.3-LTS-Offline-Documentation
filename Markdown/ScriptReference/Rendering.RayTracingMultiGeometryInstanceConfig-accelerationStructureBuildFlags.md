---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingMultiGeometryInstanceConfig-accelerationStructureBuildFlags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingMultiGeometryInstanceConfig-accelerationStructureBuildFlags.html"
source_sha256: 9ec1002e44f2e9c89b3b6b8da1d7b953ed9be0d57400b1f6fb5fc1a7f092ba61
---

# [RayTracingMultiGeometryInstanceConfig](Rendering.RayTracingMultiGeometryInstanceConfig.md).accelerationStructureBuildFlags

## Declaration

```csharp
public Rendering.RayTracingAccelerationStructureBuildFlags accelerationStructureBuildFlags;
```

### Description

The flags Unity uses when it builds the acceleration structures for the geometries referenced by this ray tracing instance configuration.

If you set `accelerationStructureBuildFlagsOverride` to `true`, Unity uses these flags and overrides the default build flags specified when creating a [RayTracingAccelerationStructure](Rendering.RayTracingAccelerationStructure.md).
