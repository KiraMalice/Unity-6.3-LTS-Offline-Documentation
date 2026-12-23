---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderUtil.GetRayGenerationShaderName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderUtil.GetRayGenerationShaderName.html"
source_sha256: 2154f991daeef60a83dc33fbe98d9a87a613c1bbd1f72458be127a6ccfbadd4d
---

# [ShaderUtil](ShaderUtil.md).GetRayGenerationShaderName

## Declaration

```csharp
public static string GetRayGenerationShaderName(Rendering.RayTracingShader s,
int shaderIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| s | The [RayTracingShader](Rendering.RayTracingShader.md) instance. |
| shaderIndex | The ray generation Shader index for which to retrieve the name. |

### Returns

**string**
The name of the ray generation Shader at the index passed using the "shaderIndex" argument.

### Description

Returns the name of a user-defined ray generation Shader from within a [RayTracingShader](Rendering.RayTracingShader.md).

Additional resources: [ShaderUtil.GetRayGenerationShaderCount](ShaderUtil.GetRayGenerationShaderCount.md).
