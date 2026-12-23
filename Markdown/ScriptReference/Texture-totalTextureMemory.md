---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Texture-totalTextureMemory.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Texture-totalTextureMemory.html"
source_sha256: 9daf4616a5ad575664e327c0087cbacfbdbaf809c3a4eccd9fcad80e8a589023
---

# [Texture](Texture.md).totalTextureMemory

## Declaration

```csharp
public static ulong totalTextureMemory;
```

### Description

The total texture memory, in bytes, that Unity would use if all textures are loaded at full resolution.

This is a theoretical value that does not take into account any input from the streaming system or manual adjustments, such as setting the [Texture2D.requestedMipmapLevel](Texture2D-requestedMipmapLevel.md) directly. To see a texture memory value that takes these inputs into account, use [Texture.desiredTextureMemory](Texture-desiredTextureMemory.md).  
  
The value only considers instances of Texture2D and CubeMap textures. It does not include any other texture types. Furthermore, it does not track any 2D and CubeMap textures created internally by the Unity Editor.
