---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Shader.SetGlobalColor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Shader.SetGlobalColor.html"
source_sha256: 5f46f4b706d5c3e7ad5e1b804f0c0a0f715c2d812c325b2337065f307311188f
---

# [Shader](Shader.md).SetGlobalColor

[Switch to Manual](../Manual/class-Shader.md "Go to Shader Component in the Manual")

## Declaration

```csharp
public static void SetGlobalColor(string name,
Color value);
```

## Declaration

```csharp
public static void SetGlobalColor(int nameID,
Color value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| nameID | The name ID of the property retrieved by [Shader.PropertyToID](Shader.PropertyToID.md). |
| name | The name of the property. |

### Description

Sets a global color property for all shaders.

Global properties are used if a shader needs them but the material does
not have them defined (for example, if the shader does not expose them
in `Properties` block).  
  
Usually this is used if you have a set of custom shaders that all use
the same "global" color (for example, color of the sun). Then you can
set the global property from script and don't have to setup the same color
in all materials.  
  
Note that unlike [Material.SetColor](Material.SetColor.md), this function doesn't do color space conversion. It is just an alias to [SetGlobalVector](Shader.SetGlobalVector.md).  
  
Additional resources: [SetGlobalFloat](Shader.SetGlobalFloat.md), [SetGlobalVector](Shader.SetGlobalVector.md), [SetGlobalTexture](Shader.SetGlobalTexture.md); [Material](Material.md) class, [ShaderLab documentation](../Manual/Shaders.md).
