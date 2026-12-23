---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.GraphicsSettings.SetShaderMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.GraphicsSettings.SetShaderMode.html"
source_sha256: fc9fa3800c14f74df32a0b992f412491b3378f986a5c9543a5811e8c7656813b
---

# [GraphicsSettings](Rendering.GraphicsSettings.md).SetShaderMode

## Declaration

```csharp
public static void SetShaderMode(Rendering.BuiltinShaderType type,
Rendering.BuiltinShaderMode mode);
```

### Parameters

| Parameter | Description |
| --- | --- |
| type | Built-in shader type to change. |
| mode | Mode to use for built-in shader. |

### Description

Set built-in shader mode.

By default, certain parts of rendering pipeline in Unity (e.g. deferred shading light calculations) use built-in shader.
However, it is possible to setup a custom shader to replace the built-in functionality, or to turn off support for it
altogether.  
  
When setting [BuiltinShaderMode.UseCustom](Rendering.BuiltinShaderMode.UseCustom.md), you also need to indicate which shader to use. See [SetCustomShader](Rendering.GraphicsSettings.SetCustomShader.md).  
  
Additional resources: [GetShaderMode](Rendering.GraphicsSettings.GetShaderMode.md), [SetCustomShader](Rendering.GraphicsSettings.SetCustomShader.md), [Graphics Settings](../Manual/class-GraphicsSettings.md).
