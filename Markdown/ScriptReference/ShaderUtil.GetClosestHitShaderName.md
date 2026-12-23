---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderUtil.GetClosestHitShaderName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderUtil.GetClosestHitShaderName.html"
source_sha256: 581c4c1cd667fa4fd14015d8e42e64f07b296d7ade1c291149aeedf1a7de7740
---

# [ShaderUtil](ShaderUtil.md).GetClosestHitShaderName

## Declaration

```csharp
public static string GetClosestHitShaderName(Rendering.RayTracingShader s);
```

### Parameters

| Parameter | Description |
| --- | --- |
| s | The [RayTracingShader](Rendering.RayTracingShader.md) instance. |

### Returns

**string**
The name of the closest hit shader.

### Description

Returns the name of a user-defined closest hit shader from within a [RayTracingShader](Rendering.RayTracingShader.md).
