---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemInfo-supportsIndirectDispatchRays.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemInfo-supportsIndirectDispatchRays.html"
source_sha256: 94d37659279ea07a6a1401ad82121c1cca2325d4939c38a91223c945e7d72ba6
---

# [SystemInfo](SystemInfo.md).supportsIndirectDispatchRays

## Declaration

```csharp
public static bool supportsIndirectDispatchRays;
```

### Description

Returns `true` if the graphics system supports indirect ray tracing dispatch. (Read Only)

This feature enables scenarios where shaders generate ray tracing data (for example ray buffers) and call arguments for the `DispatchRays` method directly into a GPU buffer allowing a GPU-driven execution flow.  
  
In DirectX 12, this feature is part of DirectX Raytracing (DXR) Tier 1.1.  
  
Additional resources: [RayTracingShader.DispatchIndirect](Rendering.RayTracingShader.DispatchIndirect.md), [CommandBuffer.DispatchRays](Rendering.CommandBuffer.DispatchRays.md), [SystemInfo.supportsRayTracingShaders](SystemInfo-supportsRayTracingShaders.md).
