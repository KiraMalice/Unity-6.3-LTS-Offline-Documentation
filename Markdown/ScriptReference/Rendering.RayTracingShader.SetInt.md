---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingShader.SetInt.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingShader.SetInt.html"
source_sha256: c4111237918a9d6033a9c4734127f62cbe18262bdf5a212d8c4d1f131e25c628
---

# [RayTracingShader](Rendering.RayTracingShader.md).SetInt

## Declaration

```csharp
public void SetInt(int nameID,
int val);
```

## Declaration

```csharp
public void SetInt(string name,
int val);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | The name of the property being set. |
| nameID | The ID of the property as given by Shader.PropertyToID. |
| val | The int value to set. |

### Description

Sets the value of a int uniform.

Only shaders defined in the .raytrace file can access the value you designate as the argument for this method. To make this value accessible to all ray tracing shader types (closest hit, any hit, miss, etc.), call the [Shader.SetGlobalInt](Shader.SetGlobalInt.md) method instead.
