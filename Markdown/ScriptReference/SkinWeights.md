---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SkinWeights.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SkinWeights.html"
source_sha256: 9eb2d731bb40b63c86147a44d1929574ea520ab239ab8fda8aae9e4581868d3e
---

# SkinWeights

enumeration

## Declaration

```csharp

```

### Description

Skin weights.

How many bones affect each vertex. This can be used when accessing the Bone Weight Buffer with [Mesh.GetBoneWeightBuffer](Mesh.GetBoneWeightBuffer.md) to determine what way the data will be ordered.  
  
Additional resources: [QualitySettings.skinWeights](QualitySettings-skinWeights.md), [SkinnedMeshRenderer.quality](SkinnedMeshRenderer-quality.md), [Mesh.GetBoneWeightBuffer](Mesh.GetBoneWeightBuffer.md).

### Properties

| Property | Description |
| --- | --- |
| [None](SkinWeights.None.md) | The mesh does not contain any bone weight data. |
| [OneBone](SkinWeights.OneBone.md) | One bone affects each vertex. When used to access Mesh.GetBoneWeightBuffer the Bone Weight buffer will contain only indices to the bones, as the weight will be set to 1. |
| [TwoBones](SkinWeights.TwoBones.md) | Two bones affect each vertex. When used to access Mesh.GetBoneWeightBuffer the Bone Weight buffer will contain two indices and two floats per vertex. |
| [FourBones](SkinWeights.FourBones.md) | Four bones affect each vertex. When used to access Mesh.GetBoneWeightBuffer the Bone Weight buffer will contain one BoneWeight per vertex. |
| [Unlimited](SkinWeights.Unlimited.md) | An unlimited number of bones affect each vertex. |
