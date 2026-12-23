---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingShader.SetVector.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingShader.SetVector.html"
source_sha256: 8e8ecedac895bb605f427c39a52b4231b4b9e11cf0073f87c5fbf4565ff3fbe1
---

# [RayTracingShader](Rendering.RayTracingShader.md).SetVector

## Declaration

```csharp
public void SetVector(string name,
Vector4 val);
```

## Declaration

```csharp
public void SetVector(int nameID,
Vector4 val);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | The name of the property being set. |
| nameID | The ID of the property as given by Shader.PropertyToID. |
| val | The vector to set. |

### Description

Sets the value for a vector uniform.

Only shaders defined in the .raytrace file can access the vector you designate as the argument for this method. To make this vector accessible to all ray tracing shader types (closest hit, any hit, miss, etc.), call the [Shader.SetGlobalVector](Shader.SetGlobalVector.md) method instead.
