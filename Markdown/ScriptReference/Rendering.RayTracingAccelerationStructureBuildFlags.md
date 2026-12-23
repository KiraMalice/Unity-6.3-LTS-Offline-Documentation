---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingAccelerationStructureBuildFlags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingAccelerationStructureBuildFlags.html"
source_sha256: 06fb84672857419e615df9cb82b6ac39527580ec57d6b7da64a37360df21cd37
---

# RayTracingAccelerationStructureBuildFlags

enumeration

## Declaration

```csharp

```

### Description

Specifies how Unity builds the acceleration structure on the GPU.

Note that some flags might not be compatible with each other.  
  
Additional resources: [Settings](Rendering.RayTracingAccelerationStructure.Settings.md), [RayTracingMeshInstanceConfig](Rendering.RayTracingMeshInstanceConfig.md), [RayTracingAABBsInstanceConfig](Rendering.RayTracingAABBsInstanceConfig.md), [BuildSettings](Rendering.RayTracingAccelerationStructure.BuildSettings.md).

### Properties

| Property | Description |
| --- | --- |
| [None](Rendering.RayTracingAccelerationStructureBuildFlags.None.md) | Specify no options for the acceleration structure build. |
| [PreferFastTrace](Rendering.RayTracingAccelerationStructureBuildFlags.PreferFastTrace.md) | Build a high quality acceleration structure, increasing build time but maximizing ray tracing performance. |
| [PreferFastBuild](Rendering.RayTracingAccelerationStructureBuildFlags.PreferFastBuild.md) | Build a lower quality acceleration structure, minimizing build time but decreasing ray tracing performance. |
| [MinimizeMemory](Rendering.RayTracingAccelerationStructureBuildFlags.MinimizeMemory.md) | Minimize the amount of temporary memory Unity uses when it builds the acceleration structure, and minimize the size of the result. |
