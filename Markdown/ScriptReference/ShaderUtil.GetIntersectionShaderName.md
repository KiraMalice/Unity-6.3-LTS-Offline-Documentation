---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderUtil.GetIntersectionShaderName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderUtil.GetIntersectionShaderName.html"
source_sha256: 032906708270f3bada3aaeeac3d37c5222be6784ad4af1a4c735a451a1c1a10d
---

# [ShaderUtil](ShaderUtil.md).GetIntersectionShaderName

## Declaration

```csharp
public static string GetIntersectionShaderName(Rendering.RayTracingShader s);
```

### Parameters

| Parameter | Description |
| --- | --- |
| s | The [RayTracingShader](Rendering.RayTracingShader.md) instance. |

### Returns

**string**
The name of the intersection Shader.

### Description

Returns the name of a user-defined intersection shader from within a [RayTracingShader](Rendering.RayTracingShader.md).
