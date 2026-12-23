---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderUtil.GetCallableShaderParamSize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderUtil.GetCallableShaderParamSize.html"
source_sha256: 75cc89e7872b22fff34c2575e11d7f3ab646cddd79a540433422832dd15b5eab
---

# [ShaderUtil](ShaderUtil.md).GetCallableShaderParamSize

## Declaration

```csharp
public static int GetCallableShaderParamSize(Rendering.RayTracingShader s,
int shaderIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| s | The [RayTracingShader](Rendering.RayTracingShader.md) instance. |
| shaderIndex | The callable shader index for which to retrieve the parameter size. |

### Returns

**int**
The parameter size in bytes.

### Description

Returns the parameter size of a user-defined callable shader from within a [RayTracingShader](Rendering.RayTracingShader.md).

Additional resources: [ShaderUtil.GetCallableShaderCount](ShaderUtil.GetCallableShaderCount.md), [ShaderUtil.GetCallableShaderName](ShaderUtil.GetCallableShaderName.md).
