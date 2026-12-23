---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderQueue.Transparent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderQueue.Transparent.html"
source_sha256: aaa8a4828d9ad15d35de2cbb82ab6712aaea6ed140d1c0110522a61078ccd26e
---

# [RenderQueue](Rendering.RenderQueue.md).Transparent

## Declaration

```csharp

```

### Description

This render queue is rendered after Geometry and AlphaTest, in back-to-front order. This value corresponds to a render queue of 3000.

Anything alpha-blended (i.e. shaders that don’t write to depth buffer) should go here (glass, particle effects).  
  
Additional resources: [Material.renderQueue](Material-renderQueue.md), [Shader.renderQueue](Shader-renderQueue.md), [subshader tags](../Manual/SL-SubShaderTags.md).
