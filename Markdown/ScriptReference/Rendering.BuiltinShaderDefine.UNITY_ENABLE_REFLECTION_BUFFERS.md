---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BuiltinShaderDefine.UNITY_ENABLE_REFLECTION_BUFFERS.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BuiltinShaderDefine.UNITY_ENABLE_REFLECTION_BUFFERS.html"
source_sha256: 436b5aa37c4e9ce2c51b9d2eb6fb91d692197ca363e10a7a84fe74e1d0af5acb
---

# [BuiltinShaderDefine](Rendering.BuiltinShaderDefine.md).UNITY\_ENABLE\_REFLECTION\_BUFFERS

## Declaration

```csharp

```

### Description

UNITY\_ENABLE\_REFLECTION\_BUFFERS is set when deferred shading renders reflection probes in deferred mode. With this option set reflections are rendered into a per-pixel buffer. This is similar to the way lights are rendered into a per-pixel buffer. UNITY\_ENABLE\_REFLECTION\_BUFFERS is on by default when using deferred shading, but you can turn it off by setting “No support” for the Deferred Reflections shader option in Graphics Settings. When the setting is off, reflection probes are rendered per-object, similar to the way forward rendering works.

Additional resources: [BuiltinShaderType.DeferredReflections](Rendering.BuiltinShaderType.DeferredReflections.md).
