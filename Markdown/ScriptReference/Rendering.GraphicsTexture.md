---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.GraphicsTexture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.GraphicsTexture.html"
source_sha256: 8ace3a92275876ab9517edda971b794b83488ecdb8647fa9eb5eb37aae946fbc
---

# GraphicsTexture

class in
UnityEngine.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Represents the view on a single texture resource that is uploaded to the graphics device.

A GraphicsTexture specifically represents the actual resource that a [Texture](Texture.md) object uploads to the GPU.
A Texture may create several different GraphicsTextures in its lifetime (such as to represent different mipmap levels or the color and depth buffers in a [RenderTexture](RenderTexture.md))
and will recreate GraphicsTextures when certain changes are made to the Texture (such as resizing). Use [Texture.graphicsTexture](Texture-graphicsTexture.md) to get a Texture's current GraphicsTexture.  
  
GraphicsTextures are useful for getting the current uploaded state of a texture on the graphics device. [GraphicsTextureDescriptor.mipCount](Rendering.GraphicsTextureDescriptor-mipCount.md) represents only the uploaded mipmap levels when using texture streaming or [mipmap limit settings](Texture2D-activeMipmapLimit.md).
Consequently, [GraphicsTextureDescriptor.width](Rendering.GraphicsTextureDescriptor-width.md) and [GraphicsTextureDescriptor.height](Rendering.GraphicsTextureDescriptor-height.md) represent the width and height of the maximum uploaded mipmap level.  
  
GraphicsTextures are purely run-time objects and cannot be saved as assets.  
  
To use a GraphicsTexture as a render target, it must have [GraphicsTextureDescriptorFlags.RenderTarget](Rendering.GraphicsTextureDescriptorFlags.RenderTarget.md) enabled in its [GraphicsTextureDescriptor.flags](Rendering.GraphicsTextureDescriptor-flags.md).  
  
Additional resources: [Texture.graphicsTexture](Texture-graphicsTexture.md), [Graphics.SetRenderTarget](Graphics.SetRenderTarget.md).

### Static Properties

| Property | Description |
| --- | --- |
| [active](Rendering.GraphicsTexture-active.md) | Currently active graphics texture. |

### Properties

| Property | Description |
| --- | --- |
| [descriptor](Rendering.GraphicsTexture-descriptor.md) | Contains all the information Unity uses to create a GraphicsTexture. |
| [state](Rendering.GraphicsTexture-state.md) | The current state of a GraphicsTexture. |
