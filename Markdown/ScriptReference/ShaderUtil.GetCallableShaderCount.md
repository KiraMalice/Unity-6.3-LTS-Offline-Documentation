---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderUtil.GetCallableShaderCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderUtil.GetCallableShaderCount.html"
source_sha256: acf507df54d570cf089bc70698d0a0043014581b0bc1a80fb02f258b4f6f92f4
---

# [ShaderUtil](ShaderUtil.md).GetCallableShaderCount

## Declaration

```csharp
public static int GetCallableShaderCount(Rendering.RayTracingShader s);
```

### Parameters

| Parameter | Description |
| --- | --- |
| s | The [RayTracingShader](Rendering.RayTracingShader.md) instance. |

### Returns

**int**
The number of callable shaders defined in the [RayTracingShader](Rendering.RayTracingShader.md) instance passed as argument.

### Description

Returns the number of callable shaders defined whitin a given [RayTracingShader](Rendering.RayTracingShader.md).

Additional resources: [ShaderUtil.GetCallableShaderName](ShaderUtil.GetCallableShaderName.md), [ShaderUtil.GetCallableShaderParamSize](ShaderUtil.GetCallableShaderParamSize.md).
