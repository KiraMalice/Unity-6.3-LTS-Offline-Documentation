---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderPipelineAsset-autodeskInteractiveTransparentShader.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderPipelineAsset-autodeskInteractiveTransparentShader.html"
source_sha256: 3876e45da71be3b71ac0d541778065a4465122ba4e72ee07dd97cd445b384635
---

# [RenderPipelineAsset](Rendering.RenderPipelineAsset.md).autodeskInteractiveTransparentShader

## Declaration

```csharp
public Shader autodeskInteractiveTransparentShader;
```

### Returns

**Shader**
Returns the default shader.

### Description

Retrieves the default Autodesk Interactive transparent [Shader](Shader.md) for this pipeline.

This method is called whenever a model with Autodesk Interactive transparent [Material](Material.md) is imported in the Editor to ensure that the [Material](Material.md) has a valid shader.
