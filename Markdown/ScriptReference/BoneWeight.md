---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BoneWeight.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BoneWeight.html"
source_sha256: 27db40275e50d7ba645509e6815a8d2c51cdb8604f505651180b372aa232332d
---

# BoneWeight

struct in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Describes 4 skinning bone weights that affect a vertex in a mesh.

Elements in this struct must be in descending order of weight value. The sum of all weight values must be 1. If a vertex is affected by fewer than 4 bones, each of the remaining weight values must be 0.  
  
Note that this struct, and the associated [Mesh.boneWeights](Mesh-boneWeights.md) and [Mesh.GetBoneWeights](Mesh.GetBoneWeights.md) APIs, describe exactly 4 bone weights per vertex. The newer [BoneWeight1](BoneWeight1.md) struct describes a single bone weight, and it can be used with the associated [Mesh.GetAllBoneWeights](Mesh.GetAllBoneWeights.md), [Mesh.SetBoneWeights](Mesh.SetBoneWeights.md) and [Mesh.GetBonesPerVertex](Mesh.GetBonesPerVertex.md) APIs to describe up to 255 bone weights per vertex. It is preferable to use [BoneWeight1](BoneWeight1.md) and its associated APIs; they offer more flexibility, and might result in small performance benefits as Unity does not have to perform unnessary conversion operations.  
  
Additional resources: [Mesh.boneWeights](Mesh-boneWeights.md), [Mesh.GetBoneWeights](Mesh.GetBoneWeights.md), [Mesh.GetAllBoneWeights](Mesh.GetAllBoneWeights.md), [Mesh.SetBoneWeights](Mesh.SetBoneWeights.md), [Mesh.GetBonesPerVertex](Mesh.GetBonesPerVertex.md), [ModelImporter.maxBonesPerVertex](ModelImporter-maxBonesPerVertex.md), [QualitySettings.skinWeights](QualitySettings-skinWeights.md), [SkinnedMeshRenderer.quality](SkinnedMeshRenderer-quality.md).

### Properties

| Property | Description |
| --- | --- |
| [boneIndex0](BoneWeight-boneIndex0.md) | Index of first bone. |
| [boneIndex1](BoneWeight-boneIndex1.md) | Index of second bone. |
| [boneIndex2](BoneWeight-boneIndex2.md) | Index of third bone. |
| [boneIndex3](BoneWeight-boneIndex3.md) | Index of fourth bone. |
| [weight0](BoneWeight-weight0.md) | Skinning weight for first bone. |
| [weight1](BoneWeight-weight1.md) | Skinning weight for second bone. |
| [weight2](BoneWeight-weight2.md) | Skinning weight for third bone. |
| [weight3](BoneWeight-weight3.md) | Skinning weight for fourth bone. |
