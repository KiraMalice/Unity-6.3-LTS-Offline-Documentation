---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderUtil.GetAnyHitShaderName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderUtil.GetAnyHitShaderName.html"
source_sha256: 53b6b51e3a0e4d82d15b36cbcedd2d74b1958af1aaaf1914b7c5410c1ee067d6
---

# [ShaderUtil](ShaderUtil.md).GetAnyHitShaderName

## Declaration

```csharp
public static string GetAnyHitShaderName(Rendering.RayTracingShader s);
```

### Parameters

| Parameter | Description |
| --- | --- |
| s | The [RayTracingShader](Rendering.RayTracingShader.md) instance. |

### Returns

**string**
The name of the any hit shader.

### Description

Returns the name of a user-defined any hit shader from within a [RayTracingShader](Rendering.RayTracingShader.md).
