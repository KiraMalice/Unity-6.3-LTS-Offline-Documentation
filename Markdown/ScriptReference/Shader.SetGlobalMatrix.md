---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Shader.SetGlobalMatrix.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Shader.SetGlobalMatrix.html"
source_sha256: 5ac56da647ba23079a9baba6b881585bedc7c17c383cc33d3e17490285a39d83
---

# [Shader](Shader.md).SetGlobalMatrix

[Switch to Manual](../Manual/class-Shader.md "Go to Shader Component in the Manual")

## Declaration

```csharp
public static void SetGlobalMatrix(string name,
Matrix4x4 value);
```

## Declaration

```csharp
public static void SetGlobalMatrix(int nameID,
Matrix4x4 value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| name | The name of the property. |

### Description

Sets a global matrix property for all shaders.

Global properties are used if a shader needs them but the material does
not have them defined (for example, if the shader does not expose them
in `Properties` block).  
  
Additional resources: [SetGlobalColor](Shader.SetGlobalColor.md), [SetGlobalFloat](Shader.SetGlobalFloat.md); [Material](Material.md) class, [ShaderLab documentation](../Manual/Shaders.md).
