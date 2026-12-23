---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderTexture-useMipMap.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderTexture-useMipMap.html"
source_sha256: dd755ca794fa31f952dbfe801d6d97dbbe967d78f63f4eb39cf6399af3d01030
---

# [RenderTexture](RenderTexture.md).useMipMap

[Switch to Manual](../Manual/class-RenderTexture.md "Go to RenderTexture Component in the Manual")

## Declaration

```csharp
public bool useMipMap;
```

### Description

Render texture has mipmaps when this flag is set.

When set to `true`, rendering into this render texture will create and generate mipmap levels. By default
render textures don't have mipmaps. This flag can be used only on render textures
that have power-of-two size.  
  
By default the mipmaps will be automatically generated. If you want to render into texture mip levels manually, set [autoGenerateMips](RenderTexture-autoGenerateMips.md) to false.  
  
Additional resources: [autoGenerateMips](RenderTexture-autoGenerateMips.md), [GenerateMips](RenderTexture.GenerateMips.md).
