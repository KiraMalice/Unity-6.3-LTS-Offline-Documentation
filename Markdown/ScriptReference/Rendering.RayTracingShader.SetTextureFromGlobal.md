---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingShader.SetTextureFromGlobal.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingShader.SetTextureFromGlobal.html"
source_sha256: c8f30797f02471d9145f84ca98dc988512ce0ddd696f39bca704db5cc26555d4
---

# [RayTracingShader](Rendering.RayTracingShader.md).SetTextureFromGlobal

## Declaration

```csharp
public void SetTextureFromGlobal(int nameID,
int globalTextureNameID);
```

## Declaration

```csharp
public void SetTextureFromGlobal(string name,
string globalTextureName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The ID of the texture as given by Shader.PropertyToID. |
| name | The name of the texture to bind. |
| globalTextureName | The name of the global resource to bind to the RayTracingShader. |
| globalTextureNameID | The ID of the global resource as given by Shader.PropertyToID. |

### Description

Binds a global texture to a [RayTracingShader](Rendering.RayTracingShader.md).

The global texture must be previously set using [Shader.SetGlobalTexture](Shader.SetGlobalTexture.md).
