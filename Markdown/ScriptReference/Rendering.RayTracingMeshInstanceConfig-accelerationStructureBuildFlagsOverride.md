---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingMeshInstanceConfig-accelerationStructureBuildFlagsOverride.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingMeshInstanceConfig-accelerationStructureBuildFlagsOverride.html"
source_sha256: 2fda44a34ee85d81ac5dbabb75855cdbdae34ed48a56eb696e3fb6efafeb343e
---

# [RayTracingMeshInstanceConfig](Rendering.RayTracingMeshInstanceConfig.md).accelerationStructureBuildFlagsOverride

## Declaration

```csharp
public bool accelerationStructureBuildFlagsOverride;
```

### Description

Whether to override the build flags specified when creating a [RayTracingAccelerationStructure](Rendering.RayTracingAccelerationStructure.md).

If you set this value to `true`, Unity uses [RayTracingMeshInstanceConfig.accelerationStructureBuildFlags](Rendering.RayTracingMeshInstanceConfig-accelerationStructureBuildFlags.md) when it builds the acceleration structure for the geometry referenced by this ray tracing instance.
