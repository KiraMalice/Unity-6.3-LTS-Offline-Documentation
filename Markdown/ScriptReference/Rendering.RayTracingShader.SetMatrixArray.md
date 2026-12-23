---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingShader.SetMatrixArray.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingShader.SetMatrixArray.html"
source_sha256: f624ee0e0b074acfdd77b99265a9bf826fc300e51cea3a9b9a84996df5d58236
---

# [RayTracingShader](Rendering.RayTracingShader.md).SetMatrixArray

## Declaration

```csharp
public void SetMatrixArray(string name,
Matrix4x4[] values);
```

## Declaration

```csharp
public void SetMatrixArray(int nameID,
Matrix4x4[] values);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | The name of the property being set. |
| nameID | The ID of the property as given by Shader.PropertyToID. |
| values | The matrix array to set. |

### Description

Sets a matrix array uniform.

Only shaders defined in the .raytrace file can access the matrix array you designate as the argument for this method. To make this matrix array accessible to all ray tracing shader types (closest hit, any hit, miss, etc.), call the [Shader.SetGlobalMatrixArray](Shader.SetGlobalMatrixArray.md) method instead.
