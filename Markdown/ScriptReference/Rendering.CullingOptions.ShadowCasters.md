---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CullingOptions.ShadowCasters.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CullingOptions.ShadowCasters.html"
source_sha256: eb36c9553c46219a45cf5d2b5fe571cb2d798693918393f99f1c0ffaa420f97c
---

# [CullingOptions](Rendering.CullingOptions.md).ShadowCasters

## Declaration

```csharp

```

### Description

When this flag is set, Unity culls shadow casters as part of the culling operation.

Default value: set, if your project uses the Scriptable Render Pipeline.  
  
If your project uses the Built-in Render Pipeline, this value is unset if [QualitySettings.shadows](QualitySettings-shadows.md) is set to [ShadowQuality.Disable](ShadowQuality.Disable.md); otherwise, it is set. Note that changing this value has no effect in the Built-in Render Pipeline.  
  
Additional resources: [ScriptableCullingParameters.cullingOptions](Rendering.ScriptableCullingParameters-cullingOptions.md), [ScriptableRenderContext.Cull](Rendering.ScriptableRenderContext.Cull.md), [CullingResults](Rendering.CullingResults.md).
