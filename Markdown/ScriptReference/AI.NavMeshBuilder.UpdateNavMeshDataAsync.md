---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshBuilder.UpdateNavMeshDataAsync.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshBuilder.UpdateNavMeshDataAsync.html"
source_sha256: cc979fdc0f6f8624dac2637ca1667f05154b2ebcb00021d49d51aa62dfb0a21c
---

# [NavMeshBuilder](AI.NavMeshBuilder.md).UpdateNavMeshDataAsync

## Declaration

```csharp
public static AsyncOperation UpdateNavMeshDataAsync(AI.NavMeshData data,
AI.NavMeshBuildSettings buildSettings,
List<NavMeshBuildSource> sources,
Bounds localBounds);
```

### Parameters

| Parameter | Description |
| --- | --- |
| data | The NavMeshData to update. |
| buildSettings | The build settings used to update the NavMeshData. The build settings are also hashed along with the data, so changing the settings is likely to cause a full rebuild. |
| sources | List of input geometry used for baking, they describe the surfaces to walk on or obstacles to avoid. |
| localBounds | Bounding box relative to position and rotation which describes to volume where the NavMesh should be built. |

### Returns

**AsyncOperation**
Can be used to check the progress of the update.

### Description

Asynchronously and incrementally updates the NavMeshData based on the sources.

Each time NavMeshData is built or updated, the source data is hashed, and the hashes are stored along with the NavMeshData.  
  
When UpdateNavMeshDataAsync() is called, first the hashes are compared and only changed portions are rebuilt. For this reason, the list of sources should always contain all the input geometry, even if they haven't moved or changed. If the list of sources is modified between calls to UpdateNavMeshDataAsync the missing/added sources are considered changes. Try to provide the sources that have not changed since the last update in the same relative order as before because their sequence can affect the values of the hashes. This measure ensures that unchanged portions don't get rebuilt unnecessarily.  
  
You must supply a [Bounds](Bounds-ctor.md) struct for the `localBounds` parameter.  
  
Additional resources: [NavMeshBuilder.Cancel](AI.NavMeshBuilder.Cancel.md).
