---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ModelImporter-minBoneWeight.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ModelImporter-minBoneWeight.html"
source_sha256: c306f9db9e8f97db15c952cfac11d97dddd5fd951feb9bb949149e3bb4281ee4
---

# [ModelImporter](ModelImporter.md).minBoneWeight

## Declaration

```csharp
public float minBoneWeight;
```

### Description

Minimum bone weight to keep.

Bone weights lower than this value will be discarded, unless they are the largest weight for a vertex. Trimming insignificant weights may improve performance. A value of 1.0 means fully weighted.  
  
Additional resources: [ModelImporter.maxBonesPerVertex](ModelImporter-maxBonesPerVertex.md), [ModelImporter.skinWeights](ModelImporter-skinWeights.md), [QualitySettings.skinWeights](QualitySettings-skinWeights.md), [SkinnedMeshRenderer.quality](SkinnedMeshRenderer-quality.md).
