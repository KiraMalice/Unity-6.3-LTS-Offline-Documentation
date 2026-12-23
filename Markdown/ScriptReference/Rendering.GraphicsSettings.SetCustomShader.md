---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.GraphicsSettings.SetCustomShader.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.GraphicsSettings.SetCustomShader.html"
source_sha256: f4c3372dbc9fd4009e634affd72099fd8109014ad69bf4cb0c57ff8ffb0fb96b
---

# [GraphicsSettings](Rendering.GraphicsSettings.md).SetCustomShader

## Declaration

```csharp
public static void SetCustomShader(Rendering.BuiltinShaderType type,
Shader shader);
```

### Parameters

| Parameter | Description |
| --- | --- |
| type | Built-in shader type to set custom shader to. |
| shader | The shader to use. |

### Description

Set custom shader to use instead of a built-in shader.

This is only used when built-in shader is set to [BuiltinShaderMode.UseCustom](Rendering.BuiltinShaderMode.UseCustom.md) mode; see [SetShaderMode](Rendering.GraphicsSettings.SetShaderMode.md).  
  
Additional resources: [GetCustomShader](Rendering.GraphicsSettings.GetCustomShader.md), [SetShaderMode](Rendering.GraphicsSettings.SetShaderMode.md), [Graphics Settings](../Manual/class-GraphicsSettings.md).
