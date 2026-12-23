---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingShader.SetBool.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingShader.SetBool.html"
source_sha256: 3cb5fd23d6659480409abc592b15f9d08902156b6558445661a25cea94106835
---

# [RayTracingShader](Rendering.RayTracingShader.md).SetBool

## Declaration

```csharp
public void SetBool(string name,
bool val);
```

## Declaration

```csharp
public void SetBool(int nameID,
bool val);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | The name of the property being set. |
| nameID | The ID of the property as given by Shader.PropertyToID. |
| val | The boolean value to set. |

### Description

Sets the value of a boolean uniform.

The value specified as argument can be used only by the shaders defined inside the .raytrace file associated with the RayTracingShader.
