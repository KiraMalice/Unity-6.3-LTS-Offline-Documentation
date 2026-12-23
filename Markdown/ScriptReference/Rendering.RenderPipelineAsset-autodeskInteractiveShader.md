---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderPipelineAsset-autodeskInteractiveShader.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderPipelineAsset-autodeskInteractiveShader.html"
source_sha256: d5cc7b0a86fa04f9b4036b69dcc6f7dd0e76b3bbf973cc7333df0a74fdc49fdb
---

# [RenderPipelineAsset](Rendering.RenderPipelineAsset.md).autodeskInteractiveShader

## Declaration

```csharp
public Shader autodeskInteractiveShader;
```

### Returns

**Shader**
Returns the default shader.

### Description

Retrieves the default Autodesk Interactive [Shader](Shader.md) for this pipeline.

This method is called whenever a model with Autodesk Interactive [Material](Material.md) is imported in the Editor to ensure that the [Material](Material.md) has a valid shader.
