---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderBufferLoadAction.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderBufferLoadAction.html"
source_sha256: 0fe8e7cbc684c6e9a6ffbbeb2b2053a28bc2cba8764d8a9d1b76b5ab9340f89a
---

# RenderBufferLoadAction

enumeration

## Declaration

```csharp

```

### Description

This enum describes what should be done on the render target when it is activated (loaded).

When the GPU starts rendering into a render target, this setting specifies the action that should be performed on the existing contents of the surface. Tile-based GPUs may get performance advantage if the load action is Clear or DontCare. The user should avoid using RenderBufferLoadAction.Load whenever possible.  
  
Please note that not all platforms have load/store actions, so this setting might be ignored at runtime. Generally mobile-oriented graphics APIs (OpenGL ES, Metal) take advantage of these settings.  
  
If you use `RenderBufferLoadAction.DontCare`, rendering might fail or produce artefacts because undefined pixels in the [depth texture](../Manual/SL-CameraDepthTexture.md) cause depth testing to fail. You can use [LoadStoreActionDebugModeSettings](Rendering.LoadStoreActionDebugModeSettings.md) to highlight undefined pixels.

### Properties

| Property | Description |
| --- | --- |
| [Load](Rendering.RenderBufferLoadAction.Load.md) | When this RenderBuffer is activated, preserve the existing contents of it. This setting is expensive on tile-based GPUs and should be avoided whenever possible. |
| [Clear](Rendering.RenderBufferLoadAction.Clear.md) | Upon activating the render buffer, clear its contents. Currently only works together with the RenderPass API. |
| [DontCare](Rendering.RenderBufferLoadAction.DontCare.md) | When this RenderBuffer is activated, the GPU is instructed not to care about the existing contents of that RenderBuffer. On tile-based GPUs this means that the RenderBuffer contents do not need to be loaded into the tile memory, providing a performance boost. |
