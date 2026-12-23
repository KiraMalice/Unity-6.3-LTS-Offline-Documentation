---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Terrain-shadowCastingMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Terrain-shadowCastingMode.html"
source_sha256: add55e1bc0f1e6eeebb0a376efc9b9d22ef4f0ef1ce0bef1421f3cdd7dfc5daf
---

# [Terrain](Terrain.md).shadowCastingMode

## Declaration

```csharp
public Rendering.ShadowCastingMode shadowCastingMode;
```

### Description

Allows you to set the shadow casting mode for the terrain.

[ShadowCastingMode](Rendering.ShadowCastingMode.md) enum defines how and if shadows are cast from this object.
Typically shadows are either cast or not, but it's also possible to make shadows two-sided (useful for otherwise single-sided geometry) or make a shadows-only object (that is otherwise invisible in the Scene, but casts a shadow).
