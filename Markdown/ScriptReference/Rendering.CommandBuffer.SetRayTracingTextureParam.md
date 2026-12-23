---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.SetRayTracingTextureParam.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.SetRayTracingTextureParam.html"
source_sha256: 871f74c68aff803645a41e0209bd63bdd37956179b83a03cdf4b91b73344aadb
---

# [CommandBuffer](Rendering.CommandBuffer.md).SetRayTracingTextureParam

## Declaration

```csharp
public void SetRayTracingTextureParam(Rendering.RayTracingShader rayTracingShader,
string name,
Rendering.RenderTargetIdentifier rt);
```

## Declaration

```csharp
public void SetRayTracingTextureParam(Rendering.RayTracingShader rayTracingShader,
int nameID,
Rendering.RenderTargetIdentifier rt);
```

### Parameters

| Parameter | Description |
| --- | --- |
| rayTracingShader | RayTracingShader to set parameter for. |
| name | Name of the texture variable in shader code. |
| nameID | The ID of the property name for the texture in shader code. Use [Shader.PropertyToID](Shader.PropertyToID.md) to get this ID. |
| rt | Texture value or identifier to set, see [RenderTargetIdentifier](Rendering.RenderTargetIdentifier.md). |

### Description

Adds a command to set a texture parameter on a [RayTracingShader](Rendering.RayTracingShader.md).

Only shaders defined in the .raytrace file can access the texture you designate as the argument for this method. To make this texture accessible to all ray tracing shader types (closest hit, any hit, or miss, for example), call the [CommandBuffer.SetGlobalTexture](Rendering.CommandBuffer.SetGlobalTexture.md) method instead.
