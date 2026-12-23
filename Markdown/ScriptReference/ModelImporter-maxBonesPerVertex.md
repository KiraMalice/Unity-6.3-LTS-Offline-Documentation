---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ModelImporter-maxBonesPerVertex.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ModelImporter-maxBonesPerVertex.html"
source_sha256: d1202dd08c43afb447a9c8552f1613ea4b21cfda2afd188b7bc4d5eb1e13ab6d
---

# [ModelImporter](ModelImporter.md).maxBonesPerVertex

## Declaration

```csharp
public int maxBonesPerVertex;
```

### Description

The maximum number of bones per vertex stored in this mesh data.

Range: 1 - 255, inclusive. Note that higher bone counts may have a performance cost, especially above 4 bones per vertex.  
  
This setting affects the underlying mesh data; vertices with more than this number will have the lowest weighted bones discarded.  
  
You can limit the number of bones that Unity takes into account when performing skinning using the [QualitySettings.skinWeights](QualitySettings-skinWeights.md) and [SkinnedMeshRenderer.quality](SkinnedMeshRenderer-quality.md) APIs. Note that these settings do not affect the underlying mesh data.  
  
Additional resources: [ModelImporter.minBoneWeight](ModelImporter-minBoneWeight.md), [QualitySettings.skinWeights](QualitySettings-skinWeights.md), [SkinnedMeshRenderer.quality](SkinnedMeshRenderer-quality.md).
