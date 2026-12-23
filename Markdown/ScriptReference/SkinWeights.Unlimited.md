---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SkinWeights.Unlimited.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SkinWeights.Unlimited.html"
source_sha256: 428db9de4385134fef96a8e44e75c9ac01bfe2492c14167e7044206cf38a6939
---

# [SkinWeights](SkinWeights.md).Unlimited

## Declaration

```csharp

```

### Description

An unlimited number of bones affect each vertex.

The count is only limited by the number of bones per vertex in the Mesh, which can be adjusted in its Import Setttings.  
  
When used to access [Mesh.GetBoneWeightBuffer](Mesh.GetBoneWeightBuffer.md) the Bone Weight buffer will contain the following data:
\* Element 0 to (mesh vertex count + 1) contain indices. These indices describe the start and end positions for the data in the rest of the buffer, ordered by mesh vertex. For example, element 0 is the start position of the data for mesh vertex 0; element 1 is the end position of the data for mesh vertex 0 and the start position of the data for mesh vertex 1, and so on.
\* Element at (mesh vertex count + 1) describes the end position for the data for the final mesh vertex.
\* After that, the [BoneWeight1](BoneWeight1.md) that relate to each mesh vertex are stored contiguously. For example, all the [BoneWeight1](BoneWeight1.md) that relate to mesh vertex 0 are contiguous, followed by all the blend shape vertices that relate to mesh vertex 1, and so on.  
  
Additional resources: [QualitySettings.skinWeights](QualitySettings-skinWeights.md).
