---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BatchCullingFlags.CullLightmappedShadowCasters.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BatchCullingFlags.CullLightmappedShadowCasters.html"
source_sha256: 5835d1fe935d1dda796f4fccaf35be7314c34403bb17947773a2e35430c4b55d
---

# [BatchCullingFlags](Rendering.BatchCullingFlags.md).CullLightmappedShadowCasters

## Declaration

```csharp

```

### Description

This culling invocation should cull static objects whose shadows have been baked in lightmaps.

This flag will only be set when [BatchCullingContext.viewType](Rendering.BatchCullingContext-viewType.md) is [BatchCullingViewType.Light](Rendering.BatchCullingViewType.Light.md), for lights that use a mixture of baked and dynamic shadows. When set, the implementation of the [OnPerformCulling](Rendering.BatchRendererGroup.OnPerformCulling.md) callback should skip renderers that affect lightmaps, adding only dynamic shadow casters to the [BatchCullingOutput](Rendering.BatchCullingOutput.md).
