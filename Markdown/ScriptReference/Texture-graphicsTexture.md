---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Texture-graphicsTexture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Texture-graphicsTexture.html"
source_sha256: 058d7cada211d3d5e2894cc3a1a18c53d9fd43c447fb75d268657e6a90a3991b
---

# [Texture](Texture.md).graphicsTexture

## Declaration

```csharp
public Rendering.GraphicsTexture graphicsTexture;
```

### Description

[GraphicsTexture](Rendering.GraphicsTexture.md) that represents the texture resource uploaded to the graphics device.

The current GraphicsTexture object corresponding to the texture.  
  
For [RenderTextures](RenderTexture.md), this returns the `GraphicsTexture` object that represents the color buffer. If the `RenderTexture` is depth-only and has a [GraphicsFormat](Experimental.Rendering.GraphicsFormat.md) of `None`, it returns the `GraphicsTexture` object representing the depth buffer.  
  
Note: When you use the Unity APIs to reinitialize the properties of a Texture object, or when a different mipmap level is streamed in, the underlying GraphicsTexture object changes. Instead of caching the value, retrieve the new GraphicsTexture by calling `Texture.graphicsTexture` again.
