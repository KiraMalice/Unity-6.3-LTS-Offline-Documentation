---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemInfo-supportsRayTracingShaders.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemInfo-supportsRayTracingShaders.html"
source_sha256: 2d8a7f4d5a5d59ac57fc2692a64f21069d5caff0869c670b9b8fe85897536758
---

# [SystemInfo](SystemInfo.md).supportsRayTracingShaders

## Declaration

```csharp
public static bool supportsRayTracingShaders;
```

### Description

Checks if ray tracing shaders are supported by the current system configuration. (Read Only)

Ray tracing support depends on the following: operating system support, GPU, graphics drivers and graphics API.  
  
In DirectX 12 (DX12), this property corresponds to DirectX Raytracing (DXR) Tier 1.0 support which adds support for the following shader types: ray generation, miss, closest hit, any hit, intersection and callable shader.  
  
Additional resources: [RayTracingShader](Rendering.RayTracingShader.md), [SystemInfo.supportsRayTracing](SystemInfo-supportsRayTracing.md).
