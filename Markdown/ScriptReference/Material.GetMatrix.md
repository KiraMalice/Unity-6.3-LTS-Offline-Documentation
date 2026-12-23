---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Material.GetMatrix.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Material.GetMatrix.html"
source_sha256: 17802671f5da04eed01364378d138e65e9e8a0a1923c5274b8ca3d0ff58e2aab
---

# [Material](Material.md).GetMatrix

[Switch to Manual](../Manual/class-Material.md "Go to Material Component in the Manual")

## Declaration

```csharp
public Matrix4x4 GetMatrix(string name);
```

## Declaration

```csharp
public Matrix4x4 GetMatrix(int nameID);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| name | The name of the property. |

### Description

Get a named matrix value from the shader.

This is mostly used with custom shaders that need extra matrix
parameters. Matrix parameters are not exposed in the material inspector,
but can be set and queried with `SetMatrix` and `GetMatrix` from scripts.  
  
Additional resources: [SetMatrix](Material.SetMatrix.md), [Materials](../Manual/Materials.md), [ShaderLab documentation](../Manual/Shaders.md), [Shader.PropertyToID](Shader.PropertyToID.md).
