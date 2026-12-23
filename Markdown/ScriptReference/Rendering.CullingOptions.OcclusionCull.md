---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CullingOptions.OcclusionCull.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CullingOptions.OcclusionCull.html"
source_sha256: 4bbd2235bea3a385106a50bd01e14727771e86bf35629deb2056ab2d376d87c9
---

# [CullingOptions](Rendering.CullingOptions.md).OcclusionCull

## Declaration

```csharp

```

### Description

When this flag is set, Unity performs occlusion culling as part of the culling operation.

Default value: set if the [Camera](Camera.md) from which you obtained the CullingParameters object has [Camera.useOcclusionCulling](Camera-useOcclusionCulling.md) set to `true`. Otherwise, unset.  
  
Additional resources: [Camera.useOcclusionCulling](Camera-useOcclusionCulling.md), [Occlusion culling](../Manual/OcclusionCulling.md), [ScriptableCullingParameters.cullingOptions](Rendering.ScriptableCullingParameters-cullingOptions.md), [ScriptableRenderContext.Cull](Rendering.ScriptableRenderContext.Cull.md), [CullingResults](Rendering.CullingResults.md).
