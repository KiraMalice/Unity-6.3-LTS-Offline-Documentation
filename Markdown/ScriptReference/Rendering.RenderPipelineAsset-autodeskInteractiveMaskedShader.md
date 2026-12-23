---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderPipelineAsset-autodeskInteractiveMaskedShader.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderPipelineAsset-autodeskInteractiveMaskedShader.html"
source_sha256: 6bd49d3b83e924f132fa48f59af01b8342927215f1e8499750d9c47772c5a94f
---

# [RenderPipelineAsset](Rendering.RenderPipelineAsset.md).autodeskInteractiveMaskedShader

## Declaration

```csharp
public Shader autodeskInteractiveMaskedShader;
```

### Returns

**Shader**
Returns the default shader.

### Description

Retrieves the default Autodesk Interactive masked [Shader](Shader.md) for this pipeline.

This method is called whenever a model with Autodesk Interactive masked [Material](Material.md) is imported in the Editor to ensure that the [Material](Material.md) has a valid shader.
