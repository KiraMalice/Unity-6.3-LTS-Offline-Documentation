---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.GenerateMips.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.GenerateMips.html"
source_sha256: 8de5bdfcfa34ddd94c940d141416fa1115a9b26395b0328cdf7d1046fd8bc5a6
---

# [CommandBuffer](Rendering.CommandBuffer.md).GenerateMips

## Declaration

```csharp
public void GenerateMips(RenderTexture rt);
```

## Declaration

```csharp
public void GenerateMips(Rendering.RenderTargetIdentifier rt);
```

### Parameters

| Parameter | Description |
| --- | --- |
| rt | The render texture requiring mipmaps generation. |

### Description

Generate mipmap levels of a render texture.

Use this function to manually re-generate mipmap levels of a render texture. The render texture has to have mipmaps ([useMipMap](RenderTexture-useMipMap.md) set to true),
and automatic mip generation turned off ([autoGenerateMips](RenderTexture-autoGenerateMips.md) set to false).  
  
On some platforms (most notably, D3D9), there is no way to manually generate render texture mip levels; in these cases this function does nothing.  
  
Additional resources: [useMipMap](RenderTexture-useMipMap.md), [autoGenerateMips](RenderTexture-autoGenerateMips.md).
