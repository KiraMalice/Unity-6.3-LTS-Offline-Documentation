---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderPipelineAsset-renderPipelineShaderTag.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderPipelineAsset-renderPipelineShaderTag.html"
source_sha256: 35faf2069d9fa94fd5957545dfc2e48ecefac9e6d5e8dbe70fee5c7fb83c9396
---

# [RenderPipelineAsset](Rendering.RenderPipelineAsset.md).renderPipelineShaderTag

## Declaration

```csharp
public string renderPipelineShaderTag;
```

### Returns

**string**
String with the Shader Tag.

### Description

Returns the Shader Tag value for the render pipeline that is described by this asset.

Any shader that doesn't match this tag will be stripped out of builds using this [RenderPipelineAsset](Rendering.RenderPipelineAsset.md).
