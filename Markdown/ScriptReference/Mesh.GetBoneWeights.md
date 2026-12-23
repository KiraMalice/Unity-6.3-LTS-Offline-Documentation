---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh.GetBoneWeights.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh.GetBoneWeights.html"
source_sha256: 1a5cbb020e064161432b96ed811689eb6a0d0067b07b5baf62fcd13571be5e67
---

# [Mesh](Mesh.md).GetBoneWeights

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public void GetBoneWeights(List<BoneWeight> boneWeights);
```

### Parameters

| Parameter | Description |
| --- | --- |
| boneWeights | A list of [BoneWeight](BoneWeight.md) structs to populate. |

### Description

Gets the bone weights for the Mesh.

Use this method instead of [Mesh.boneWeights](Mesh-boneWeights.md) if you want to avoid allocating a new array with every access.  
  
The [BoneWeight](BoneWeight.md) at each index corresponds to the vertex with the same index if this mesh has bone weights defined. Otherwise the list will be empty.  
  
Note that this property uses [BoneWeight](BoneWeight.md) structs, which represent exactly 4 bone weights per vertex. The newer [BoneWeight1](BoneWeight1.md) struct describes a single bone weight, and it can be used with the associated [Mesh.GetAllBoneWeights](Mesh.GetAllBoneWeights.md), [Mesh.SetBoneWeights](Mesh.SetBoneWeights.md) and [Mesh.GetBonesPerVertex](Mesh.GetBonesPerVertex.md) APIs to describe up to 255 bone weights per vertex. It is preferable to use [BoneWeight1](BoneWeight1.md) and its associated APIs; they offer more flexibility, and might result in small performance benefits as Unity does not have to perform unnessary conversion operations.  
  
Additional resources: [Mesh.boneWeights](Mesh-boneWeights.md), [Mesh.GetAllBoneWeights](Mesh.GetAllBoneWeights.md), [Mesh.SetBoneWeights](Mesh.SetBoneWeights.md), [Mesh.GetBonesPerVertex](Mesh.GetBonesPerVertex.md), [ModelImporter.maxBonesPerVertex](ModelImporter-maxBonesPerVertex.md), [QualitySettings.skinWeights](QualitySettings-skinWeights.md), [SkinnedMeshRenderer.quality](SkinnedMeshRenderer-quality.md).
