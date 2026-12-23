---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.LightEvent.AfterShadowMapPass.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.LightEvent.AfterShadowMapPass.html"
source_sha256: 6ed5d24362ad4a007345beaa0ae56e881f4e0057365e04da047fb6f39be1b298
---

# [LightEvent](Rendering.LightEvent.md).AfterShadowMapPass

## Declaration

```csharp

```

### Description

After shadowmap pass is rendered.

When this event is triggered, all shadow casters in pass have already been rendered, and current render target is still the shadowmap.  
  
This event differs from [LightEvent.AfterShadowMap](Rendering.LightEvent.AfterShadowMap.md) in that for light types that render shadows using multiple passes, the event triggers after each pass. Additional control over when this event triggers can be achieved by passing a [ShadowMapPass](Rendering.ShadowMapPass.md) mask to [Light.AddCommandBuffer](Light.AddCommandBuffer.md).
