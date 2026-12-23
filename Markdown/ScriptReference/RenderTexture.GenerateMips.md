---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderTexture.GenerateMips.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderTexture.GenerateMips.html"
source_sha256: c45a170b17672ec627899d9c0d97e0106de066b314744418d3a340f3180d30a5
---

# [RenderTexture](RenderTexture.md).GenerateMips

[Switch to Manual](../Manual/class-RenderTexture.md "Go to RenderTexture Component in the Manual")

## Declaration

```csharp
public void GenerateMips();
```

### Description

Generate mipmap levels of a render texture.

Use this function to manually re-generate mipmap levels of a render texture. The render texture has to have mipmaps ([useMipMap](RenderTexture-useMipMap.md) set to true),
and automatic mip generation turned off ([autoGenerateMips](RenderTexture-autoGenerateMips.md) set to false).  
  
On some platforms (most notably, D3D9), there is no way to manually generate render texture mip levels; in these cases this function does nothing.  
  
Additional resources: [useMipMap](RenderTexture-useMipMap.md), [autoGenerateMips](RenderTexture-autoGenerateMips.md).
