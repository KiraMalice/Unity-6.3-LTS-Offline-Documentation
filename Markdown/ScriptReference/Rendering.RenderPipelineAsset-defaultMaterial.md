---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderPipelineAsset-defaultMaterial.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderPipelineAsset-defaultMaterial.html"
source_sha256: 4b899de9099ae8bca9c9ce35642f3a3cf32d7f1d7ecc83a40e0a8f7ac3218447
---

# [RenderPipelineAsset](Rendering.RenderPipelineAsset.md).defaultMaterial

## Declaration

```csharp
public Material defaultMaterial;
```

### Returns

**Material**
Default material.

### Description

Return the default [Material](Material.md) for this pipeline.

This is used whenever a 3D object is created in the Editor.  
  
 Note: This material is also applied to imported submeshes with 0 triangles.
