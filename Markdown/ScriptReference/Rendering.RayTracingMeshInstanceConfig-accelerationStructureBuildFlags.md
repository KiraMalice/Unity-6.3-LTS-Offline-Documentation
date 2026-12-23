---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingMeshInstanceConfig-accelerationStructureBuildFlags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingMeshInstanceConfig-accelerationStructureBuildFlags.html"
source_sha256: 92f1455e2f471fa244eebd89166fd1f415d733f2f632d5b203af4a8755ecb55a
---

# [RayTracingMeshInstanceConfig](Rendering.RayTracingMeshInstanceConfig.md).accelerationStructureBuildFlags

## Declaration

```csharp
public Rendering.RayTracingAccelerationStructureBuildFlags accelerationStructureBuildFlags;
```

### Description

The flags Unity uses when it builds the acceleration structure for the geometry referenced by this ray tracing instance configuration.

If you set `accelerationStructureBuildFlagsOverride` to `true`, Unity uses these flags and overrides the default build flags specified when creating a [RayTracingAccelerationStructure](Rendering.RayTracingAccelerationStructure.md).
