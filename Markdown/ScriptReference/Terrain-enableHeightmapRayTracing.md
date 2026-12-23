---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Terrain-enableHeightmapRayTracing.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Terrain-enableHeightmapRayTracing.html"
source_sha256: 633ada0eafd39a827006fd2d3170445e27deb631fbee20230d3d389b5efeb4f1
---

# [Terrain](Terrain.md).enableHeightmapRayTracing

## Declaration

```csharp
public bool enableHeightmapRayTracing;
```

### Description

When this options is enabled, Terrain heightmap geometries will be added in acceleration structures used for Ray Tracing.

Use [RayTracingAccelerationStructure.CullInstances](Rendering.RayTracingAccelerationStructure.CullInstances.md) function to add Terrain heightmap geometries to the acceleration structure.  
  
Additional resources: [RayTracingAccelerationStructure](Rendering.RayTracingAccelerationStructure.md), [SystemInfo.supportsRayTracing](SystemInfo-supportsRayTracing.md).
