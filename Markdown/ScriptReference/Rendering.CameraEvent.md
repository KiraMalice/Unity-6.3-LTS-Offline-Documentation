---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CameraEvent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CameraEvent.html"
source_sha256: 7ee0138dd35817e11822c92f3e9a629936ba80b7ec0c79c93b2d65f0bb3f30b0
---

# CameraEvent

enumeration

## Declaration

```csharp

```

### Description

Defines a place in camera's rendering to attach [CommandBuffer](Rendering.CommandBuffer.md) objects to.

Unity's rendering loop can be extended by adding so called "command buffers" at various points in camera rendering. For example, you could add some custom geometry to be drawn right after the skybox is drawn.  
  
Additional resources: [CommandBuffer](Rendering.CommandBuffer.md), [LightEvent](Rendering.LightEvent.md), [command buffers overview](../Manual/GraphicsCommandBuffers.md).

### Properties

| Property | Description |
| --- | --- |
| [BeforeDepthTexture](Rendering.CameraEvent.BeforeDepthTexture.md) | Before camera's depth texture is generated. |
| [AfterDepthTexture](Rendering.CameraEvent.AfterDepthTexture.md) | After camera's depth texture is generated. |
| [BeforeDepthNormalsTexture](Rendering.CameraEvent.BeforeDepthNormalsTexture.md) | Before camera's depth+normals texture is generated. |
| [AfterDepthNormalsTexture](Rendering.CameraEvent.AfterDepthNormalsTexture.md) | After camera's depth+normals texture is generated. |
| [BeforeGBuffer](Rendering.CameraEvent.BeforeGBuffer.md) | Before deferred rendering G-buffer is rendered. |
| [AfterGBuffer](Rendering.CameraEvent.AfterGBuffer.md) | After deferred rendering G-buffer is rendered. |
| [BeforeLighting](Rendering.CameraEvent.BeforeLighting.md) | Before lighting pass in deferred rendering. |
| [AfterLighting](Rendering.CameraEvent.AfterLighting.md) | After lighting pass in deferred rendering. |
| [BeforeFinalPass](Rendering.CameraEvent.BeforeFinalPass.md) | Before final geometry pass in deferred lighting. |
| [AfterFinalPass](Rendering.CameraEvent.AfterFinalPass.md) | After final geometry pass in deferred lighting. |
| [BeforeForwardOpaque](Rendering.CameraEvent.BeforeForwardOpaque.md) | Before opaque objects in forward rendering. |
| [AfterForwardOpaque](Rendering.CameraEvent.AfterForwardOpaque.md) | After opaque objects in forward rendering. |
| [BeforeImageEffectsOpaque](Rendering.CameraEvent.BeforeImageEffectsOpaque.md) | Before image effects that happen between opaque & transparent objects. |
| [AfterImageEffectsOpaque](Rendering.CameraEvent.AfterImageEffectsOpaque.md) | After image effects that happen between opaque & transparent objects. |
| [BeforeSkybox](Rendering.CameraEvent.BeforeSkybox.md) | Before skybox is drawn. |
| [AfterSkybox](Rendering.CameraEvent.AfterSkybox.md) | After skybox is drawn. |
| [BeforeForwardAlpha](Rendering.CameraEvent.BeforeForwardAlpha.md) | Before transparent objects in forward rendering. |
| [AfterForwardAlpha](Rendering.CameraEvent.AfterForwardAlpha.md) | After transparent objects in forward rendering. |
| [BeforeImageEffects](Rendering.CameraEvent.BeforeImageEffects.md) | Before image effects. |
| [AfterImageEffects](Rendering.CameraEvent.AfterImageEffects.md) | After image effects. |
| [AfterEverything](Rendering.CameraEvent.AfterEverything.md) | After camera has done rendering everything. |
| [BeforeReflections](Rendering.CameraEvent.BeforeReflections.md) | Before reflections pass in deferred rendering. |
| [AfterReflections](Rendering.CameraEvent.AfterReflections.md) | After reflections pass in deferred rendering. |
| [BeforeHaloAndLensFlares](Rendering.CameraEvent.BeforeHaloAndLensFlares.md) | Before halo and lens flares. |
| [AfterHaloAndLensFlares](Rendering.CameraEvent.AfterHaloAndLensFlares.md) | After halo and lens flares. |
