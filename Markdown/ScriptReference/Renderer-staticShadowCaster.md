---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Renderer-staticShadowCaster.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Renderer-staticShadowCaster.html"
source_sha256: 463187296efbabf5cb8df1b0bd41ed903d25d0b14cbdd345e50ababb9edd59f0
---

# [Renderer](Renderer.md).staticShadowCaster

## Declaration

```csharp
public bool staticShadowCaster;
```

### Description

Is this renderer a static shadow caster?

When enabled, Unity considers this renderer as being static for the sake of shadow rendering. If the SRP implements cached shadow maps, this field indicates to the render pipeline what renderers are considered static and what renderers are considered dynamic.
