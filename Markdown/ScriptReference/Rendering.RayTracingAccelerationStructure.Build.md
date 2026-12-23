---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingAccelerationStructure.Build.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingAccelerationStructure.Build.html"
source_sha256: 239cb34700b13ef237886c8b6fd0058c30df89e7343dc45490f4fef241018468
---

# [RayTracingAccelerationStructure](Rendering.RayTracingAccelerationStructure.md).Build

## Declaration

```csharp
public void Build();
```

## Declaration

```csharp
public void Build(Vector3 relativeOrigin);
```

## Declaration

```csharp
public void Build(Rendering.RayTracingAccelerationStructure.BuildSettings buildSettings);
```

### Description

Builds acceleration structures on the GPU. Allocates any GPU memory required for storing acceleration structure data.

To ensure that the acceleration structure is up to date, call this method before using the acceleration structure in ray tracing shaders (for example before a [RayTracingShader.Dispatch](Rendering.RayTracingShader.Dispatch.md) call) or when using inline ray tracing.  
  
Additional resources: [SystemInfo.supportsRayTracingShaders](SystemInfo-supportsRayTracingShaders.md), [SystemInfo.supportsInlineRayTracing](SystemInfo-supportsInlineRayTracing.md), [CommandBuffer.BuildRayTracingAccelerationStructure](Rendering.CommandBuffer.BuildRayTracingAccelerationStructure.md).
