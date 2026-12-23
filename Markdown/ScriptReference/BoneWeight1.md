---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BoneWeight1.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BoneWeight1.html"
source_sha256: dfe9ffcda452a579f626ef4cda710ff64eeeadb03fe2a0210357d9ec42b5664d
---

# BoneWeight1

struct in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Describes a bone weight that affects a vertex in a mesh.

This struct can be used with the [Mesh.GetAllBoneWeights](Mesh.GetAllBoneWeights.md), [Mesh.SetBoneWeights](Mesh.SetBoneWeights.md) and [Mesh.GetBonesPerVertex](Mesh.GetBonesPerVertex.md) APIs to describe up to 255 bone weights per vertex.  
  
Note that the older [BoneWeight](BoneWeight.md) struct, and the associated [Mesh.boneWeights](Mesh-boneWeights.md) and [Mesh.GetBoneWeights](Mesh.GetBoneWeights.md) APIs, describe exactly 4 bone weights per vertex. It is preferable to use [BoneWeight1](BoneWeight1.md) and its associated APIs; they offer more flexibility, and might result in small performance benefits as Unity does not have to perform unnecessary conversion operations.  
  
Additional resources: [Mesh.SetBoneWeights](Mesh.SetBoneWeights.md), [Mesh.GetAllBoneWeights](Mesh.GetAllBoneWeights.md), [Mesh.GetBonesPerVertex](Mesh.GetBonesPerVertex.md), [Mesh.boneWeights](Mesh-boneWeights.md), [Mesh.GetBoneWeights](Mesh.GetBoneWeights.md), [ModelImporter.maxBonesPerVertex](ModelImporter-maxBonesPerVertex.md), [QualitySettings.skinWeights](QualitySettings-skinWeights.md), [SkinnedMeshRenderer.quality](SkinnedMeshRenderer-quality.md).

### Properties

| Property | Description |
| --- | --- |
| [boneIndex](BoneWeight1-boneIndex.md) | Index of bone. |
| [weight](BoneWeight1-weight.md) | Skinning weight for bone. |
