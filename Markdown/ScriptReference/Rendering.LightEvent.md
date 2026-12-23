---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.LightEvent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.LightEvent.html"
source_sha256: 85918e4918271e9a5662744703f87a70eccb5f8df7de5fd547111e8a78847811
---

# LightEvent

enumeration

## Declaration

```csharp

```

### Description

Defines a place in light's rendering to attach [CommandBuffer](Rendering.CommandBuffer.md) objects to.

Unity's rendering loop can be extended by adding so called "command buffers" at various points in light rendering; mostly related to shadows. For example, you could do custom processing of the shadow map after it is rendered.  
  
Additional resources: [CommandBuffer](Rendering.CommandBuffer.md), [CameraEvent](Rendering.CameraEvent.md), [command buffers overview](../Manual/GraphicsCommandBuffers.md).

### Properties

| Property | Description |
| --- | --- |
| [BeforeShadowMap](Rendering.LightEvent.BeforeShadowMap.md) | Before shadowmap is rendered. |
| [AfterShadowMap](Rendering.LightEvent.AfterShadowMap.md) | After shadowmap is rendered. |
| [BeforeScreenspaceMask](Rendering.LightEvent.BeforeScreenspaceMask.md) | Before directional light screenspace shadow mask is computed. |
| [AfterScreenspaceMask](Rendering.LightEvent.AfterScreenspaceMask.md) | After directional light screenspace shadow mask is computed. |
| [BeforeShadowMapPass](Rendering.LightEvent.BeforeShadowMapPass.md) | Before shadowmap pass is rendered. |
| [AfterShadowMapPass](Rendering.LightEvent.AfterShadowMapPass.md) | After shadowmap pass is rendered. |
