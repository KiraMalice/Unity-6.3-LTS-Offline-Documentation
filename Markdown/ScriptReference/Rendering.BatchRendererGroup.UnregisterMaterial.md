---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BatchRendererGroup.UnregisterMaterial.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BatchRendererGroup.UnregisterMaterial.html"
source_sha256: cde8d049129d8d900d54eb8621fc14b304ba606a36791625f7872627abcb7934
---

# [BatchRendererGroup](Rendering.BatchRendererGroup.md).UnregisterMaterial

## Declaration

```csharp
public void UnregisterMaterial(Rendering.BatchMaterialID material);
```

### Parameters

| Parameter | Description |
| --- | --- |
| material | `BatchRendererGroup` Material ID. |

### Description

Unregister the Material ID associated with `BatchRendererGroup`. Each deregistration of a specific Material reduces its number of owners by 1.
