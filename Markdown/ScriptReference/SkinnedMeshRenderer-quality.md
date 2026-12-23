---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SkinnedMeshRenderer-quality.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SkinnedMeshRenderer-quality.html"
source_sha256: 0a310499602c7eeb43de9f4ed40c950ccb69cd6ac2969374be365d049f9f66ae
---

# [SkinnedMeshRenderer](SkinnedMeshRenderer.md).quality

[Switch to Manual](../Manual/class-SkinnedMeshRenderer.md "Go to SkinnedMeshRenderer Component in the Manual")

## Declaration

```csharp
public SkinQuality quality;
```

### Description

The maximum number of bones per vertex that are taken into account during skinning.

The value can be either One Bone, Two Bones, Four Bones or Auto. Note that higher bone counts may have a performance cost, especially above 4 bones per vertex.  
  
This setting does not change the underlying mesh data; it only affects the number of bone weights that Unity uses when performing skinning. This means that a mesh can have bone weight data that is unused due to this setting. You can change this value at runtime.  
  
You can set this value for all meshes in the project using [QualitySettings.skinWeights](QualitySettings-skinWeights.md). You can set the maximum number of bone weights that mesh data stores per vertex using [ModelImporter.maxBonesPerVertex](ModelImporter-maxBonesPerVertex.md).  
  
Additional resources: [ModelImporter.maxBonesPerVertex](ModelImporter-maxBonesPerVertex.md), [ModelImporter.minBoneWeight](ModelImporter-minBoneWeight.md), [ModelImporter.skinWeights](ModelImporter-skinWeights.md), [QualitySettings.skinWeights](QualitySettings-skinWeights.md), [BoneWeight](BoneWeight.md), [BoneWeight1](BoneWeight1.md).
