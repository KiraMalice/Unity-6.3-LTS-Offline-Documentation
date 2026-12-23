---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BuiltinShaderMode.UseCustom.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BuiltinShaderMode.UseCustom.html"
source_sha256: 2323ca8ce9aa5302ee694bfb9a45bc42ba1de6634c6d63822fc0ff813725e2f0
---

# [BuiltinShaderMode](Rendering.BuiltinShaderMode.md).UseCustom

## Declaration

```csharp

```

### Description

Use custom shader instead of built-in one.

This is useful for implementing custom functionality. For example, by default deferred shading does shading calculations
that match the Standard shader lighting model. But if you'd want to use a different BRDF, or use a custom deferred G-buffer
layout, then you'd need to override [BuiltinShaderType.DeferredShading](Rendering.BuiltinShaderType.DeferredShading.md) with your own custom shader.  
  
Additional resources: [GraphicsSettings.SetShaderMode](Rendering.GraphicsSettings.SetShaderMode.md), GraphicsSettings.SetCustomMode, [BuiltinShaderType](Rendering.BuiltinShaderType.md), [Graphics Settings](../Manual/class-GraphicsSettings.md).
