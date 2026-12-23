---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingShader.SetFloats.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingShader.SetFloats.html"
source_sha256: f08142fd62b4e9471e7bb8de579bab8b8a00cfdf03565595e3ded4bb83da7932
---

# [RayTracingShader](Rendering.RayTracingShader.md).SetFloats

## Declaration

```csharp
public void SetFloats(string name,
params float[] values);
```

## Declaration

```csharp
public void SetFloats(int nameID,
params float[] values);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | The name of the property being set. |
| nameID | The ID of the property as given by Shader.PropertyToID. |
| values | The float array to set. |

### Description

Sets the values for a float array uniform.

Only shaders defined in the .raytrace file can access the values you designate as the argument for this method. To make these values accessible to all ray tracing shader types (closest hit, any hit, miss, etc.), call the [Shader.SetGlobalFloatArray](Shader.SetGlobalFloatArray.md) method instead.
