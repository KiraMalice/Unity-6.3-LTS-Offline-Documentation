---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh.GetAllBoneWeights.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh.GetAllBoneWeights.html"
source_sha256: 0017291edf25cd15597bb73b3f5e1797ca21f7e9b648220ecf052361479f05a6
---

# [Mesh](Mesh.md).GetAllBoneWeights

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public NativeArray<BoneWeight1> GetAllBoneWeights();
```

### Returns

**NativeArray<BoneWeight1>**
Returns all non-zero bone weights for the Mesh, in vertex index order. The array uses Allocator.None and does not have to be manually disposed. The data remains valid until the mesh is modified or destroyed.

### Description

Gets the bone weights for the Mesh.

Use [Mesh.GetBonesPerVertex](Mesh.GetBonesPerVertex.md) to get the number of non-zero weights for each vertex, and then use that to iterate over this data.  
  
For each vertex, the [BoneWeight1](BoneWeight1.md) structs are sorted by [BoneWeight1.weight](BoneWeight1-weight.md), in descending order.  
  
Additional resources: [Mesh.SetBoneWeights](Mesh.SetBoneWeights.md), [Mesh.GetBonesPerVertex](Mesh.GetBonesPerVertex.md), [Mesh.boneWeights](Mesh-boneWeights.md), [Mesh.GetBoneWeights](Mesh.GetBoneWeights.md) [ModelImporter.maxBonesPerVertex](ModelImporter-maxBonesPerVertex.md), [QualitySettings.skinWeights](QualitySettings-skinWeights.md), [SkinnedMeshRenderer.quality](SkinnedMeshRenderer-quality.md).

```csharp
using UnityEngine;

public class TestSkinnedMesh : MonoBehaviour {
    void Start()
    {
        // Get a reference to the mesh
        var skinnedMeshRenderer = GetComponent<SkinnedMeshRenderer>();
        var mesh = skinnedMeshRenderer.sharedMesh;

        // Get the number of bone weights per vertex
        var bonesPerVertex = mesh.GetBonesPerVertex();
        if (bonesPerVertex.Length == 0)
        {
             return;
        }

        // Get all the bone weights, in vertex index order
        var boneWeights = mesh.GetAllBoneWeights();

        // Keep track of where we are in the array of BoneWeights, as we iterate over the vertices
        var boneWeightIndex = 0;

        // Iterate over the vertices
        for (var vertIndex = 0; vertIndex < mesh.vertexCount; vertIndex++)
        {
            var totalWeight = 0f;
            var numberOfBonesForThisVertex = bonesPerVertex[vertIndex];
            Debug.Log("This vertex has " + numberOfBonesForThisVertex + " bone influences");

            // For each vertex, iterate over its BoneWeights
            for (var i = 0; i < numberOfBonesForThisVertex; i++)
            {
                var currentBoneWeight = boneWeights[boneWeightIndex];
                totalWeight += currentBoneWeight.weight;
                if (i > 0)
                {
                    Debug.Assert(boneWeights[boneWeightIndex - 1].weight >= currentBoneWeight.weight);
                }
                boneWeightIndex++;
            }
            Debug.Assert(Mathf.Approximately(1f, totalWeight));
        }
    }
}
```
