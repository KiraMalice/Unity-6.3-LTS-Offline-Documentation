---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingShader.SetFloat.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingShader.SetFloat.html"
source_sha256: 0b62694df003d77d324392471eb627703b4b18fd25ba9e3fca17c5bddcef9c49
---

# [RayTracingShader](Rendering.RayTracingShader.md).SetFloat

## Declaration

```csharp
public void SetFloat(string name,
float val);
```

## Declaration

```csharp
public void SetFloat(int nameID,
float val);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | The name of the property being set. |
| nameID | The ID of the property as given by Shader.PropertyToID. |
| val | The float value to set. |

### Description

Sets the value of a float uniform.

Only shaders defined in the .raytrace file can access the value you designate as the argument for this method. To make this value accessible to all ray tracing shader types (closest hit, any hit, miss, etc.), call the [Shader.SetGlobalFloat](Shader.SetGlobalFloat.md) method instead.
