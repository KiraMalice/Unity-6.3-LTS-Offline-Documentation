---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CombineInstance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CombineInstance.html"
source_sha256: d7b0169e1b23d7caf4afbcfa1540b8a32220d9a2c7aba3b43631c94a12c4c791
---

# CombineInstance

struct in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

A struct that describes a single mesh to be merged with other instances into a combined mesh.

Use this `CombineInstance` struct with the [Mesh.CombineMeshes](Mesh.CombineMeshes.md) method to merge multiple meshes into a single combined mesh. You must create a `CombineInstance` for each mesh you want to combine. If a mesh contains multiple sub-meshes, you must create a separate `CombineInstance` for each sub-mesh.

```csharp
using UnityEngine;

// This script combines the meshes from children into a single new Mesh.
// The combined mesh is assigned to the MeshFilter of this GameObject.
// The original meshes are not destroyed, but their GameObjects are disabled.

[RequireComponent(typeof(MeshFilter), typeof(MeshRenderer))]
public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        MeshFilter[] meshFilters = GetComponentsInChildren<MeshFilter>();
        CombineInstance[] instances = new CombineInstance[meshFilters.Length];

        for (int i = 0; i < meshFilters.Length; i++)
        {
            var meshFilter = meshFilters[i];
            
            instances[i] = new CombineInstance
            {
                mesh = meshFilter.sharedMesh,
                transform = meshFilter.transform.localToWorldMatrix,
            };

            meshFilter.gameObject.SetActive(false);
        }

        Mesh combinedMesh = new Mesh();
        combinedMesh.CombineMeshes(instances);
        gameObject.GetComponent<MeshFilter>().sharedMesh = combinedMesh;
        gameObject.SetActive(true);
    }
}
```

Additional resources: [Mesh.CombineMeshes](Mesh.CombineMeshes.md), [Mesh.subMeshCount](Mesh-subMeshCount.md).

### Properties

| Property | Description |
| --- | --- |
| [lightmapScaleOffset](CombineInstance-lightmapScaleOffset.md) | The baked lightmap UV scale and offset applied to the Mesh. |
| [mesh](CombineInstance-mesh.md) | The Mesh to be combined with the other meshes. |
| [realtimeLightmapScaleOffset](CombineInstance-realtimeLightmapScaleOffset.md) | The real-time lightmap UV scale and offset applied to the Mesh. |
| [subMeshIndex](CombineInstance-subMeshIndex.md) | The index of the sub-mesh to be combined with the other meshes. |
| [transform](CombineInstance-transform.md) | A matrix used to transform vertices before combining meshes. |
