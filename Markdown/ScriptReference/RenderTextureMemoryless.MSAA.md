---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderTextureMemoryless.MSAA.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderTextureMemoryless.MSAA.html"
source_sha256: 73441e8bf2c4b069d7ca4e5fa37cd181203c7552fe99e349a250fe40237872f7
---

# [RenderTextureMemoryless](RenderTextureMemoryless.md).MSAA

## Declaration

```csharp

```

### Description

Render texture color pixels are memoryless when [RenderTexture.antiAliasing](RenderTexture-antiAliasing.md) is set to 2, 4 or 8.

Note that memoryless render textures are only supported on iOS/tvOS 10.0+ Metal. Render textures are read/write protected and stored in CPU or GPU memory on other platforms.  
  
Additional resources: [RenderTexture.memorylessMode](RenderTexture-memorylessMode.md), [RenderTexture](RenderTexture.md).
