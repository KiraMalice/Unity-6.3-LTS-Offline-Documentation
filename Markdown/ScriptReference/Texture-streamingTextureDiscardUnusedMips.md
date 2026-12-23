---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Texture-streamingTextureDiscardUnusedMips.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Texture-streamingTextureDiscardUnusedMips.html"
source_sha256: bde04af0fe33127f059edef00db224ad41b0dac888c4cb70eace861b6ab8f44c
---

# [Texture](Texture.md).streamingTextureDiscardUnusedMips

## Declaration

```csharp
public static bool streamingTextureDiscardUnusedMips;
```

### Description

This property forces the streaming Texture system to discard all unused mipmaps instead of caching them until the Texture [memory budget](../Manual/TextureStreaming#memory-budget.html) is exceeded. This is useful when you profile or write tests to keep a predictable set of Textures in memory.

Additional resources: [Texture.streamingTextureForceLoadAll](Texture-streamingTextureForceLoadAll.md).
