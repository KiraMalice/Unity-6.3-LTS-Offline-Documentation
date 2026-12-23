---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderTexture-autoGenerateMips.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderTexture-autoGenerateMips.html"
source_sha256: ea359276e13a14f5803265e7e79abfeb69c25ac4f4b3182544318685d7a61e17
---

# [RenderTexture](RenderTexture.md).autoGenerateMips

[Switch to Manual](../Manual/class-RenderTexture.md "Go to RenderTexture Component in the Manual")

## Declaration

```csharp
public bool autoGenerateMips;
```

### Description

Mipmap levels are generated automatically when this flag is set.

When a render texture is with mipmaps ([useMipMap](RenderTexture-useMipMap.md)), then by default rendering into it generates all the mipmap levels. The mipmap
generation happens automatically only after rendering into this render texture; when active render target is switched to some other render texture.  
  
If you want to render into mip levels manually, or control when mipmap generation happens (via [GenerateMips](RenderTexture.GenerateMips.md)), set this variable to false.
Default value is true.  
  
Additional resources: [useMipMap](RenderTexture-useMipMap.md), [GenerateMips](RenderTexture.GenerateMips.md).
