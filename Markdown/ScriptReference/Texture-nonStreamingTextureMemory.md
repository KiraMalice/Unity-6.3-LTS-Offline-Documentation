---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Texture-nonStreamingTextureMemory.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Texture-nonStreamingTextureMemory.html"
source_sha256: b20bdfe6feeef16f20782fa4fdab25a1029e61ee73dc4b84d089945dec69e6b2
---

# [Texture](Texture.md).nonStreamingTextureMemory

## Declaration

```csharp
public static ulong nonStreamingTextureMemory;
```

### Description

The amount of memory Unity allocates for non-streaming Textures in the scene. This only includes instances of Texture2D and CubeMap Textures. This does not include any other Texture types, or 2D and CubeMap Textures that Unity creates internally.
