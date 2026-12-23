---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ModelImporter-skinWeights.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ModelImporter-skinWeights.html"
source_sha256: 7b94f143f3812098a3e53723246337b0bf785453f78de77807874f3f39e29740
---

# [ModelImporter](ModelImporter.md).skinWeights

## Declaration

```csharp
public ModelImporterSkinWeights skinWeights;
```

### Description

Skin weights import options.

To import more than 4 bone weights per vertex, set this property to [ModelImporterSkinWeights.Custom](ModelImporterSkinWeights.Custom.md) and set [ModelImporter.maxBonesPerVertex](ModelImporter-maxBonesPerVertex.md) to the required number. You may also limit the number of bones to less than 4, or set a threshold for the weights via [ModelImporter.minBoneWeight](ModelImporter-minBoneWeight.md).  
  
Note that [QualitySettings.skinWeights](QualitySettings-skinWeights.md) and [SkinnedMeshRenderer.quality](SkinnedMeshRenderer-quality.md) can limit the number of bone weights that Unity uses for skinning. Ensure that these values are set to Auto, if you want to use more than 4 bone weights per vertex.  
  
Additional resources: [ModelImporter.maxBonesPerVertex](ModelImporter-maxBonesPerVertex.md), [ModelImporter.minBoneWeight](ModelImporter-minBoneWeight.md),[QualitySettings.skinWeights](QualitySettings-skinWeights.md), [SkinnedMeshRenderer.quality](SkinnedMeshRenderer-quality.md).
