---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Shader.SetGlobalVector.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Shader.SetGlobalVector.html"
source_sha256: af86e0bb32cc12585d6bb52f98283e9d6b8398dd0005b70804169b72e864293d
---

# [Shader](Shader.md).SetGlobalVector

[Switch to Manual](../Manual/class-Shader.md "Go to Shader Component in the Manual")

## Declaration

```csharp
public static void SetGlobalVector(string name,
Vector4 value);
```

## Declaration

```csharp
public static void SetGlobalVector(int nameID,
Vector4 value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| name | The name of the property. |

### Description

Sets a global vector property for all shaders.

Global properties are used if a shader needs them but the material does
not have them defined (for example, if the shader does not expose them
in `Properties` block).  
  
Usually this is used if you have a set of custom shaders that all use
the same "global" vector (for example, wind direction). Then you can
set the global property from script and don't have to setup the same vector
in all materials.  
  
Additional resources: [SetGlobalFloat](Shader.SetGlobalFloat.md), [SetGlobalColor](Shader.SetGlobalColor.md), [SetGlobalTexture](Shader.SetGlobalTexture.md); [Material](Material.md) class, [ShaderLab documentation](../Manual/Shaders.md).
