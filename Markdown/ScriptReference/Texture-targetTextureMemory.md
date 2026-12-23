---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Texture-targetTextureMemory.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Texture-targetTextureMemory.html"
source_sha256: 19ec20af13178e8b39b4256f3bec647aa9d8bce5147fb4d44235ecec1533b454
---

# [Texture](Texture.md).targetTextureMemory

## Declaration

```csharp
public static ulong targetTextureMemory;
```

### Description

Total texture memory usage in bytes after applying the memory budget and loading all textures.

Indicates the memory allocated to textures in the scene after loading all textures and applying the [Texture memory budget](../Manual/TextureStreaming-configure.md#memory-budget.html), considering mipmap streaming settings. As Unity loads or unloads texture mipmaps, the [Texture.currentTextureMemory](Texture-currentTextureMemory.md) value approaches the `targetTextureMemory`.  
  
The value only considers instances of Texture2D and CubeMap textures. It does not include any other texture types. Furthermore, it does not track any 2D and CubeMap textures created internally by the Unity Editor.
