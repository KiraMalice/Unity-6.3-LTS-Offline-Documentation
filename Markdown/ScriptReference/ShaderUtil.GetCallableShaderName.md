---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderUtil.GetCallableShaderName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderUtil.GetCallableShaderName.html"
source_sha256: 7ea0141aa130b8df34ed3ef0d6b2b693878497d88a24825dd6297c19bce4b0b2
---

# [ShaderUtil](ShaderUtil.md).GetCallableShaderName

## Declaration

```csharp
public static string GetCallableShaderName(Rendering.RayTracingShader s,
int shaderIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| s | The [RayTracingShader](Rendering.RayTracingShader.md) instance. |
| shaderIndex | The callable Shader index for which to retrieve the name. |

### Returns

**string**
The name of the callable Shader at the index passed using the "shaderIndex" argument.

### Description

Returns the name of a user-defined callable Shader from within a [RayTracingShader](Rendering.RayTracingShader.md).

Additional resources: [ShaderUtil.GetCallableShaderCount](ShaderUtil.GetCallableShaderCount.md), [ShaderUtil.GetCallableShaderParamSize](ShaderUtil.GetCallableShaderParamSize.md).
