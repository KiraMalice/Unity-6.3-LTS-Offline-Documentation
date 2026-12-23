---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderUtil.GetMissShaderName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderUtil.GetMissShaderName.html"
source_sha256: c6f15a336eeebc3d038f84fd12b4042180a15714040be40e67466242520e7914
---

# [ShaderUtil](ShaderUtil.md).GetMissShaderName

## Declaration

```csharp
public static string GetMissShaderName(Rendering.RayTracingShader s,
int shaderIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| s | The [RayTracingShader](Rendering.RayTracingShader.md) instance. |
| shaderIndex | The miss Shader index for which to retrieve the name. |

### Returns

**string**
The name of the miss Shader at the index passed using the "shaderIndex" argument.

### Description

Returns the name of a user-defined miss Shader from within a [RayTracingShader](Rendering.RayTracingShader.md).

Additional resources: [ShaderUtil.GetMissShaderCount](ShaderUtil.GetMissShaderCount.md), [ShaderUtil.GetMissShaderRayPayloadSize](ShaderUtil.GetMissShaderRayPayloadSize.md).
