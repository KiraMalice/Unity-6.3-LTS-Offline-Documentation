---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BuiltinShaderMode.Disabled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BuiltinShaderMode.Disabled.html"
source_sha256: 27a1ee8d75ab72a599c273f6dbd5d5f78bf8eb07fdcba5049a2e82f8a72a9299
---

# [BuiltinShaderMode](Rendering.BuiltinShaderMode.md).Disabled

## Declaration

```csharp

```

### Description

Don't use any shader, effectively disabling the functionality.

This is primarily used as a build size optimization, for example if you know the project never uses deferred shading,
you could disable support for it in [Graphics Settings](../Manual/class-GraphicsSettings.md) and save some build data size.  
  
When [BuiltinShaderType.DeferredReflections](Rendering.BuiltinShaderType.DeferredReflections.md) is disabled, then in deferred shading the reflection probes are done in
per-object way, instead of a separate deferred per-pixel reflections pass.  
  
Additional resources: [GraphicsSettings.SetShaderMode](Rendering.GraphicsSettings.SetShaderMode.md), [BuiltinShaderType](Rendering.BuiltinShaderType.md), [Graphics Settings](../Manual/class-GraphicsSettings.md).
