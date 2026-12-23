---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ShadowSplitData-shadowCascadeBlendCullingFactor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ShadowSplitData-shadowCascadeBlendCullingFactor.html"
source_sha256: 83add72654518d5c99dd3b5d7ee913bc86e82d82a6e26044fbff810adf55e40f
---

# [ShadowSplitData](Rendering.ShadowSplitData.md).shadowCascadeBlendCullingFactor

## Declaration

```csharp
public float shadowCascadeBlendCullingFactor;
```

### Description

A multiplier applied to the radius of the culling sphere.  
  
Values must be in the range 0 to 1. With higher values, Unity culls more objects. Lower makes the cascades share more rendered objects. Using lower values allows blending between different cascades as they then share objects.
