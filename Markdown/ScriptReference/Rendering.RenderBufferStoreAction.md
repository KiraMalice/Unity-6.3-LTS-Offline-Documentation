---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderBufferStoreAction.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderBufferStoreAction.html"
source_sha256: 4a7265bb3081a7292b74075d9127f503543c241470e0d7debc99d0beee3c176b
---

# RenderBufferStoreAction

enumeration

## Declaration

```csharp

```

### Description

This enum describes what should be done on the render target when the GPU is done rendering into it.

When the GPU is done rendering into a render target, this setting specifies the action that should be performed on the rendering results. Tile-based GPUs may get performance advantage if the store action is DontCare. For example, this setting can be useful if the depth buffer contents are not needed after rendering the frame.  
  
Please note that not all platforms have load/store actions, so this setting might be ignored at runtime. Generally mobile-oriented graphics APIs (OpenGL ES, Metal) take advantage of these settings.  
  
If you use `RenderBufferLoadAction.DontCare`, rendering might fail or produce artefacts because undefined pixels in the [depth texture](../Manual/SL-CameraDepthTexture.md) cause depth testing to fail. You can use [LoadStoreActionDebugModeSettings](Rendering.LoadStoreActionDebugModeSettings.md) to highlight undefined pixels.

### Properties

| Property | Description |
| --- | --- |
| [Store](Rendering.RenderBufferStoreAction.Store.md) | The RenderBuffer contents need to be stored to RAM. If the surface has MSAA enabled, this stores the non-resolved surface. |
| [Resolve](Rendering.RenderBufferStoreAction.Resolve.md) | Resolve the MSAA surface. |
| [StoreAndResolve](Rendering.RenderBufferStoreAction.StoreAndResolve.md) | Resolve the MSAA surface, but also store the multisampled version. |
| [DontCare](Rendering.RenderBufferStoreAction.DontCare.md) | The contents of the RenderBuffer are not needed and can be discarded. Tile-based GPUs will skip writing out the surface contents altogether, providing performance boost. |
