---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemInfo-supportsInlineRayTracing.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemInfo-supportsInlineRayTracing.html"
source_sha256: 8d17e990727048b4a55591814873e725f41a7fa30202eced3f6b424654d10046
---

# [SystemInfo](SystemInfo.md).supportsInlineRayTracing

## Declaration

```csharp
public static bool supportsInlineRayTracing;
```

### Description

Is inline ray tracing (ray query) supported? (Read Only)

Inline ray tracing is an alternative form of ray tracing available in compute shaders and rasterization stages through the `RayQuery` HLSL object. In DirectX 12 (DX12), this property corresponds to DirectX Raytracing (DXR) Tier 1.1 support.  
  
The `RayQuery` object is defined in HLSL when you use the DirectX 12 and DirectX Shader Compiler (DXC). Other shader compilers that different platforms use either don’t define the `RayQuery` object or its name is different. Because of this, the recommended approach is to include the `UnityRayQuery.cginc` header and use the `UnityRayQuery` object instead of `RayQuery`.  
  
Additional resources: [Shader.SetGlobalRayTracingAccelerationStructure](Shader.SetGlobalRayTracingAccelerationStructure.md), [ComputeShader.SetRayTracingAccelerationStructure](ComputeShader.SetRayTracingAccelerationStructure.md), [SystemInfo.supportsRayTracingShaders](SystemInfo-supportsRayTracingShaders.md).
