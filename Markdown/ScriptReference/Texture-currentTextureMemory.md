---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Texture-currentTextureMemory.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Texture-currentTextureMemory.html"
source_sha256: cb45adc38e8de56240c4bee984834f06ae350050ff5d39569d9d58c105e62759
---

# [Texture](Texture.md).currentTextureMemory

## Declaration

```csharp
public static ulong currentTextureMemory;
```

### Description

The amount of memory that all Textures in the scene use.

Provides a snapshot of the amount of memory used while the mipmap streaming and budget are applied. The amount of memory used trends toward [Texture.targetTextureMemory](Texture-targetTextureMemory.md) as the Texture mipmaps are loaded or unloaded.
Additional resources: [Texture.targetTextureMemory](Texture-targetTextureMemory.md).
