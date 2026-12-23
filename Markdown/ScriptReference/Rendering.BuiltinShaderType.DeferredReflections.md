---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BuiltinShaderType.DeferredReflections.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BuiltinShaderType.DeferredReflections.html"
source_sha256: 4bc16b0641519935548725b0bb6709cffa14e43cff787ff6c51ea22150ec157c
---

# [BuiltinShaderType](Rendering.BuiltinShaderType.md).DeferredReflections

## Declaration

```csharp

```

### Description

Shader used for deferred reflection probes.

When using deferred shading, [reflection probes](ReflectionProbe.md) are rendered in "deferred" way by default.
All deferred objects in the Scene get per-pixel reflection probes that are calculated using this shader.  
  
When setting deferred reflections shader to "disabled" ([BuiltinShaderMode.Disabled](Rendering.BuiltinShaderMode.Disabled.md)), reflection probes are done in
per-object way, similar to how forward rendering computes them.  
  
Additional resources: [GraphicsSettings.SetShaderMode](Rendering.GraphicsSettings.SetShaderMode.md), [BuiltinShaderMode](Rendering.BuiltinShaderMode.md), [Graphics Settings](../Manual/class-GraphicsSettings.md).
