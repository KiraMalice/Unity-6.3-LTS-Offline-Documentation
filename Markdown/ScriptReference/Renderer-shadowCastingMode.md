---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Renderer-shadowCastingMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Renderer-shadowCastingMode.html"
source_sha256: f6469913d985942dd1b63157caba36524297b3b32c7f51ae44ac1cfe1744e77a
---

# [Renderer](Renderer.md).shadowCastingMode

## Declaration

```csharp
public Rendering.ShadowCastingMode shadowCastingMode;
```

### Description

Does this object cast shadows?

[ShadowCastingMode](Rendering.ShadowCastingMode.md) enum defines how and if shadows are cast from this object.
Typically shadows are either cast or not, but it's also possible to make shadows two-sided
(useful for otherwise single-sided geometry) or make a shadows-only object (that is
otherwise invisible in the Scene, but casts a shadow).  
  
Additional resources: [ShadowCastingMode](Rendering.ShadowCastingMode.md), [receiveShadows](Renderer-receiveShadows.md), [Light.shadows](Light-shadows.md).
