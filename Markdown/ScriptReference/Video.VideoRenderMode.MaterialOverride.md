---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Video.VideoRenderMode.MaterialOverride.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Video.VideoRenderMode.MaterialOverride.html"
source_sha256: 959c8deda50510968172090f317510640e64f20e86de9c5dd770143cb5b5aae4
---

# [VideoRenderMode](Video.VideoRenderMode.md).MaterialOverride

## Declaration

```csharp

```

### Description

Draw the video content into a user-specified property of the current GameObject's material.

In this mode, the [VideoPlayer](Video.VideoPlayer.md) writes each decoded frame directly into a texture property of the material on a target [Renderer](Renderer.md). Use this mode to show video on the texture of scene objects such as televisions or computer screens.

- Use [VideoPlayer.targetMaterialRenderer](Video.VideoPlayer-targetMaterialRenderer.md) to select which [Renderer](Renderer.md) receives the video. If you don't set this property, the [VideoPlayer](Video.VideoPlayer.md) uses the first [Renderer](Renderer.md) on the same [GameObject](GameObject.md).
- Use [VideoPlayer.targetMaterialProperty](Video.VideoPlayer-targetMaterialProperty.md) to choose which texture property the video binds to. If you don't set this property, the [VideoPlayer](Video.VideoPlayer.md) uses the main texture of the material.

Compared with [VideoRenderMode.RenderTexture](Video.VideoRenderMode.RenderTexture.md), this mode doesn't require a [RenderTexture](RenderTexture.md) asset or extra material setup. The video targets the existing material directly.  
  
The video writes into one specific texture property of the material. To show the same video on multiple GameObject instances with this mode, each GameObject needs its own [VideoPlayer](Video.VideoPlayer.md) or its own material instance. To share a single video across many GameObject instances from one [VideoPlayer](Video.VideoPlayer.md), use [VideoRenderMode.RenderTexture](Video.VideoRenderMode.RenderTexture.md) instead. Assign the same [RenderTexture](RenderTexture.md) to each material that displays the video.
