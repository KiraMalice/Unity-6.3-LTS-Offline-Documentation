---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ShadowCastingMode.TwoSided.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ShadowCastingMode.TwoSided.html"
source_sha256: 339e931e73b173cff6105fd8bcab25e9e47a99a8498dd184b78d3b92bd78697e
---

# [ShadowCastingMode](Rendering.ShadowCastingMode.md).TwoSided

## Declaration

```csharp

```

### Description

Shadows are cast from this object, treating it as two-sided.

Shadow rendering will turn off backface culling, even if object's shader has backface culling on. This means that single-sided objects (like a Plane or a Quad) will cast shadows, even if the light is behind them.  
  
Additional resources: [Renderer.shadowCastingMode](Renderer-shadowCastingMode.md).
