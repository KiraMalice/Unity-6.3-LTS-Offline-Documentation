---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CullingOptions.DisablePerObjectCulling.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CullingOptions.DisablePerObjectCulling.html"
source_sha256: e480aa4214b12781afb6b645e418a8e8aa0f8ee202caec2fe2288d09c3cb2b16
---

# [CullingOptions](Rendering.CullingOptions.md).DisablePerObjectCulling

## Declaration

```csharp

```

### Description

When this flag is set, Unity does not perform per-object culling.

By default, when using a Scriptable Render Pipeline, Unity performs per-object culling for Lights and Reflection Probes. This means that Unity pairs visible Lights and Reflection Probes with visible Renderers in their zone of influence when it performs a culling operation.  
  
When this flag is set, Unity does not perform per-object culling of Lights or Reflection Probes. If you are creating a custom Scriptable Render Pipeline that does not use per-object lighting, set this flag to avoid wasted CPU operations.  
  
Default value: unset.  
  
Additional resources: [ScriptableCullingParameters.cullingOptions](Rendering.ScriptableCullingParameters-cullingOptions.md), [ScriptableRenderContext.Cull](Rendering.ScriptableRenderContext.Cull.md), [CullingResults](Rendering.CullingResults.md).
