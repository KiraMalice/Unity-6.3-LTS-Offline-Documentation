---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderPipelineAsset-defaultShader.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderPipelineAsset-defaultShader.html"
source_sha256: a05ceea58df065f49b9e8f2e1908625ebe8d3900305c363e50772573405eede7
---

# [RenderPipelineAsset](Rendering.RenderPipelineAsset.md).defaultShader

## Declaration

```csharp
public Shader defaultShader;
```

### Returns

**Shader**
Default shader.

### Description

Return the default [Shader](Shader.md) for this pipeline.

This is called whenever a [Material](Material.md) is created in the Editor to ensure that the [Material](Material.md) has a valid shader
