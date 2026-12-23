---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingShader.SetTexture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingShader.SetTexture.html"
source_sha256: 54cb052f243fca48eed581c6eddb141c4157d5f2c22206ef72ffb22062d2e5a4
---

# [RayTracingShader](Rendering.RayTracingShader.md).SetTexture

## Declaration

```csharp
public void SetTexture(string name,
Texture texture);
```

## Declaration

```csharp
public void SetTexture(int nameID,
Texture texture);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The ID of the resource as given by Shader.PropertyToID. |
| name | The name of the texture being set. |
| texture | The texture to bind. |

### Description

Binds a texture resource. This can be a input or an output texture (UAV).

Only shaders defined in the .raytrace file can access the texture you designate as the argument for this method. To make this texture accessible to all ray tracing shader types (closest hit, any hit, miss, etc.), call the [Shader.SetGlobalTexture](Shader.SetGlobalTexture.md) method instead.
