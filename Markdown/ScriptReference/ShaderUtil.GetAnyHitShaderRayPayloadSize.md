---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderUtil.GetAnyHitShaderRayPayloadSize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderUtil.GetAnyHitShaderRayPayloadSize.html"
source_sha256: 0da6d0ff4c639187c8cd370b348e8361e0c18eb2abdcabb4ca2292c27a7f88d0
---

# [ShaderUtil](ShaderUtil.md).GetAnyHitShaderRayPayloadSize

## Declaration

```csharp
public static int GetAnyHitShaderRayPayloadSize(Rendering.RayTracingShader s);
```

### Parameters

| Parameter | Description |
| --- | --- |
| s | The [RayTracingShader](Rendering.RayTracingShader.md) instance. |

### Returns

**int**
The ray payload size in bytes.

### Description

Returns the ray payload size of a user-defined any hit shader from within a [RayTracingShader](Rendering.RayTracingShader.md).
