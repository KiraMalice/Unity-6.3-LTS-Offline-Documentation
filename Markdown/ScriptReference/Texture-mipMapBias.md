---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Texture-mipMapBias.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Texture-mipMapBias.html"
source_sha256: f2be258d347a924421746569638a918cc85fceee9a4cb331d23b308b099c4165
---

# [Texture](Texture.md).mipMapBias

## Declaration

```csharp
public float mipMapBias;
```

### Description

The mipmap bias of the Texture.

A positive bias makes a Texture appear extra blurry, while a negative bias sharpens the Texture.  
  
Note that using large negative bias can reduce performance, so it's not recommended to use more than -0.5 negative bias. In most cases you can achieve better sharpening of the Texture by using anisotropic filtering.  
  
Mipmap bias doesn't work with the following:

- MaterialPropertyBlocks.
- Some graphics APIs. For example Metal, or OpenGL ES unless you use custom shaders.

Additional resources: [Texture.anisoLevel](Texture-anisoLevel.md), [Texture assets](../Manual/Textures.md).
