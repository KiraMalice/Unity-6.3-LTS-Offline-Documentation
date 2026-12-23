---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderPipelineAsset-defaultSpeedTree7Shader.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderPipelineAsset-defaultSpeedTree7Shader.html"
source_sha256: 5e769e9ab75a8558339459a30dc3e1880ef197a6890a4b7a1cd9e5e3ac95da3a
---

# [RenderPipelineAsset](Rendering.RenderPipelineAsset.md).defaultSpeedTree7Shader

## Declaration

```csharp
public Shader defaultSpeedTree7Shader;
```

### Description

Return the default SpeedTree v7 [Shader](Shader.md) for this pipeline.

This shader will be used during the import process of SpeedTree v7 assets. If `null` is returned, the default "Nature/SpeedTree" will be used. Note that the shader should contain a BillboardShader dependency to specify the shader used for billboards.
