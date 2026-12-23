---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderUtil.GetMissShaderCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderUtil.GetMissShaderCount.html"
source_sha256: 54fd8e82692ff36b63df6b29d5fe7f096d76a5c756f914ed0d28f8e746c25141
---

# [ShaderUtil](ShaderUtil.md).GetMissShaderCount

## Declaration

```csharp
public static int GetMissShaderCount(Rendering.RayTracingShader s);
```

### Parameters

| Parameter | Description |
| --- | --- |
| s | The [RayTracingShader](Rendering.RayTracingShader.md) instance. |

### Returns

**int**
The number of miss Shaders defined in the [RayTracingShader](Rendering.RayTracingShader.md) instance passed as argument.

### Description

Returns the number of miss Shaders defined whitin a given [RayTracingShader](Rendering.RayTracingShader.md).

Additional resources: [ShaderUtil.GetMissShaderName](ShaderUtil.GetMissShaderName.md), [ShaderUtil.GetMissShaderRayPayloadSize](ShaderUtil.GetMissShaderRayPayloadSize.md).
