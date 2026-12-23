---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Renderer-reflectionProbeUsage.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Renderer-reflectionProbeUsage.html"
source_sha256: 16784724cd8c2a590b9629faa436859a3221efbd39a921171d72215c09e42a2c
---

# [Renderer](Renderer.md).reflectionProbeUsage

## Declaration

```csharp
public Rendering.ReflectionProbeUsage reflectionProbeUsage;
```

### Description

Should reflection probes be used for this Renderer?

If enabled and reflection probes are present in the Scene, a reflection texture
will be picked for this object and set as a built-in shader uniform variable.
Surface shaders use this information automatically.
