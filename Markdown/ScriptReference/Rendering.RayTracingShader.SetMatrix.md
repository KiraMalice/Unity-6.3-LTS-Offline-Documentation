---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingShader.SetMatrix.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingShader.SetMatrix.html"
source_sha256: 1c1d9ded2bb201a6fd26e74d5b9e5230ab525e541b87316c8fd3e56433244808
---

# [RayTracingShader](Rendering.RayTracingShader.md).SetMatrix

## Declaration

```csharp
public void SetMatrix(string name,
Matrix4x4 val);
```

## Declaration

```csharp
public void SetMatrix(int nameID,
Matrix4x4 val);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | The name of the property being set. |
| nameID | The ID of the property as given by Shader.PropertyToID. |
| val | The matrix to set. |

### Description

Sets the value of a matrix uniform.

Only shaders defined in the .raytrace file can access the matrix you designate as the argument for this method. To make this matrix accessible to all ray tracing shader types (closest hit, any hit, miss, etc.), call the [Shader.SetGlobalMatrix](Shader.SetGlobalMatrix.md) method instead.
