---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.ShapeModule-textureBilinearFiltering.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.ShapeModule-textureBilinearFiltering.html"
source_sha256: ac6d68a6db9df338916ec40f291576a9a4808d25d3ea0974796c8cb272776b9a
---

# [ParticleSystem.ShapeModule](ParticleSystem.ShapeModule.md).textureBilinearFiltering

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public bool textureBilinearFiltering;
```

### Description

When enabled, the system takes four neighboring samples from the Texture then combines them to give the final particle value.

Enabling this option increases the performance cost, but reduces abrupt color changes when particles spawn between neighboring pixels on the source Texture.
Additional resources: [ParticleSystem.ShapeModule.texture](ParticleSystem.ShapeModule-texture.md).
