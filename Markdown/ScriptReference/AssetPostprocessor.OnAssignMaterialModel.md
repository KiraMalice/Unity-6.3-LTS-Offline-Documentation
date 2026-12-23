---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetPostprocessor.OnAssignMaterialModel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetPostprocessor.OnAssignMaterialModel.html"
source_sha256: a986863f675c8a0a3d2663dfc93c5f65cd68436b14c297bc50c0f31874713bfc
---

# [AssetPostprocessor](AssetPostprocessor.md).OnAssignMaterialModel(Material,Renderer)

## Declaration

```csharp

```

### Description

Feeds a source material.

The returned material will be assigned to the renderer.
If you return null, Unity will use its default material finding / generation method to assign a material.
The `sourceMaterial` is generated directly from the model before importing and will be destroyed immediately after OnAssignMaterial.
