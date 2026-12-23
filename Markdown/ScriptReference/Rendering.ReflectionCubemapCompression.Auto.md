---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ReflectionCubemapCompression.Auto.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ReflectionCubemapCompression.Auto.html"
source_sha256: 9bb52d97ab59ce7c62ca73eba34008bbb83ac05c489cc9deca8f00e6a0befed2
---

# [ReflectionCubemapCompression](Rendering.ReflectionCubemapCompression.md).Auto

## Declaration

```csharp

```

### Description

Baked Reflection cubemap will be compressed if compression format is suitable.

Some texture compression formats produce bad wrapping artifacts when used on cubemaps, for example PVRTC. On platforms that use these formats, baked reflection cubemaps will be left uncompressed.  
  
**Note**: PVRTC format is deprecated. Use ASTC or ETC format instead.
