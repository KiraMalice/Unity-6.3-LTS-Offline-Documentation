---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.GraphicsTextureState.Initializing.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.GraphicsTextureState.Initializing.html"
source_sha256: a6af22ae352da63beafdea1294babb551bd1838374dc5e7187219cfd8f0dc1e6
---

# [GraphicsTextureState](Rendering.GraphicsTextureState.md).Initializing

## Declaration

```csharp

```

### Description

The descriptor is initialized and the work to create the GraphicsTexture has been queued on the render thread.

If threaded texture creation is allowed, then the GraphicsTexture will first be created on a worker thread before transferring to the render thread.  
  
Additional resources: [GraphicsTextureDescriptor](Rendering.GraphicsTextureDescriptor.md), [GraphicsTexture.descriptor](Rendering.GraphicsTexture-descriptor.md), [Texture.allowThreadedTextureCreation](Texture-allowThreadedTextureCreation.md).
