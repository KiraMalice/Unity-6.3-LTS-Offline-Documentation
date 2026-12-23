---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ModelImporter.CreateDefaultMaskForClip.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ModelImporter.CreateDefaultMaskForClip.html"
source_sha256: b52882f2bfa866e01abdbf8518291792b983d0a28fbf0cf8cb4ba0f8330c1319
---

# [ModelImporter](ModelImporter.md).CreateDefaultMaskForClip

## Declaration

```csharp
public void CreateDefaultMaskForClip(ModelImporterClipAnimation clip);
```

### Parameters

| Parameter | Description |
| --- | --- |
| clip | Clip to which the mask will be applied. |

### Description

Creates a mask that matches the model hierarchy, and applies it to the provided [ModelImporterClipAnimation](ModelImporterClipAnimation.md).

When writing an [AssetPostprocessor](AssetPostprocessor.md), use this method with your created clips to apply a mask that matches the transform hierarchy in the [ModelImporter](ModelImporter.md).
