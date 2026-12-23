---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderUtil.GetClosestHitShaderRayPayloadSize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderUtil.GetClosestHitShaderRayPayloadSize.html"
source_sha256: d34e52e180ae1b6e92b40320a3042a318449b824880121144ed20e6ddf350ee8
---

# [ShaderUtil](ShaderUtil.md).GetClosestHitShaderRayPayloadSize

## Declaration

```csharp
public static int GetClosestHitShaderRayPayloadSize(Rendering.RayTracingShader s);
```

### Parameters

| Parameter | Description |
| --- | --- |
| s | The [RayTracingShader](Rendering.RayTracingShader.md) instance. |

### Returns

**int**
The ray payload size in bytes.

### Description

Returns the ray payload size of a user-defined closest hit shader from within a [RayTracingShader](Rendering.RayTracingShader.md).
