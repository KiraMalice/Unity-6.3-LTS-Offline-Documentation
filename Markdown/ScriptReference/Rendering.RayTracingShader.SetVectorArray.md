---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingShader.SetVectorArray.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingShader.SetVectorArray.html"
source_sha256: c41973bf6c0b5fbbdd1359b760436929889e2fa9097d82a951694262a13b616f
---

# [RayTracingShader](Rendering.RayTracingShader.md).SetVectorArray

## Declaration

```csharp
public void SetVectorArray(int nameID,
Vector4[] values);
```

## Declaration

```csharp
public void SetVectorArray(string name,
Vector4[] values);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | The name of the property being set. |
| nameID | The ID of the property as given by Shader.PropertyToID. |
| values | The array of vectors to set. |

### Description

Sets a vector array uniform.

Only shaders defined in the .raytrace file can access the vector array you designate as the argument for this method.
To make this vector array accessible to all ray tracing shader types (closest hit, any hit, miss, etc.) call the [Shader.SetGlobalVectorArray](Shader.SetGlobalVectorArray.md) instead.
