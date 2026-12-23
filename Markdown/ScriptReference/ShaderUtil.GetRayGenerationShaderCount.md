---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderUtil.GetRayGenerationShaderCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderUtil.GetRayGenerationShaderCount.html"
source_sha256: 538a34956af25c79194edc06ace314dae0f803d61079cfc1b32b5a9f820dd334
---

# [ShaderUtil](ShaderUtil.md).GetRayGenerationShaderCount

## Declaration

```csharp
public static int GetRayGenerationShaderCount(Rendering.RayTracingShader s);
```

### Parameters

| Parameter | Description |
| --- | --- |
| s | The [RayTracingShader](Rendering.RayTracingShader.md) instance. |

### Returns

**int**
The number of ray generation Shaders defined in the [RayTracingShader](Rendering.RayTracingShader.md) instance passed as argument.

### Description

Returns the number of ray generation Shaders defined whitin a given [RayTracingShader](Rendering.RayTracingShader.md).

Additional resources: [ShaderUtil.GetRayGenerationShaderName](ShaderUtil.GetRayGenerationShaderName.md).
