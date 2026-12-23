---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BatchRendererGroup.RegisterMaterial.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BatchRendererGroup.RegisterMaterial.html"
source_sha256: 2eb2c20cae231ca262396865c4e75c1863c551f42b745bb83ac5278dd51b67f6
---

# [BatchRendererGroup](Rendering.BatchRendererGroup.md).RegisterMaterial

## Declaration

```csharp
public Rendering.BatchMaterialID RegisterMaterial(Material material);
```

### Parameters

| Parameter | Description |
| --- | --- |
| material | Unity Material. |

### Returns

**BatchMaterialID**
BatchRendererGroup Material ID.

### Description

Registers a Material in `BatchRendererGroup` and returns its `BatchMaterialID`. Each registration of a specific Material increases its number of owners by 1.
