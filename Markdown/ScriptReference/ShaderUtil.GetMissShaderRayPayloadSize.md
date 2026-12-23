---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderUtil.GetMissShaderRayPayloadSize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderUtil.GetMissShaderRayPayloadSize.html"
source_sha256: a9c46fea76a66fef3e1c323f818514ba3643e06bbd23c79f48736795d405a75c
---

# [ShaderUtil](ShaderUtil.md).GetMissShaderRayPayloadSize

## Declaration

```csharp
public static int GetMissShaderRayPayloadSize(Rendering.RayTracingShader s,
int shaderIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| s | The [RayTracingShader](Rendering.RayTracingShader.md) instance. |
| shaderIndex | The miss Shader index for which to retrieve the ray payload size. |

### Returns

**int**
The ray payload size in bytes.

### Description

Returns the ray payload size of a user-defined miss Shader from within a [RayTracingShader](Rendering.RayTracingShader.md).

Additional resources: [ShaderUtil.GetMissShaderCount](ShaderUtil.GetMissShaderCount.md), [ShaderUtil.GetMissShaderName](ShaderUtil.GetMissShaderName.md).
