---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshBuilder.BuildNavMeshData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshBuilder.BuildNavMeshData.html"
source_sha256: 81b8bde741ceda9135fc2b93dd06d47557fac8183b841d28503545d374c249c3
---

# [NavMeshBuilder](AI.NavMeshBuilder.md).BuildNavMeshData

## Declaration

```csharp
public static AI.NavMeshData BuildNavMeshData(AI.NavMeshBuildSettings buildSettings,
List<NavMeshBuildSource> sources,
Bounds localBounds,
Vector3 position,
Quaternion rotation);
```

### Parameters

| Parameter | Description |
| --- | --- |
| buildSettings | Settings for the bake process, see [NavMeshBuildSettings](AI.NavMeshBuildSettings.md). |
| sources | List of input geometry used for baking, they describe the surfaces to walk on or obstacles to avoid. |
| localBounds | Bounding box relative to position and rotation which describes the volume where the NavMesh should be built. Empty bounds is treated as no bounds, i.e. the NavMesh will cover all the inputs. |
| position | Center of the NavMeshData. This specifies the origin for the NavMesh tiles (Additional resources: [NavMeshBuildSettings.tileSize](AI.NavMeshBuildSettings-tileSize.md)). |
| rotation | Orientation of the NavMeshData, you can use this to generate NavMesh with an arbitrary up-vector – e.g. for walkable vertical surfaces. |

### Returns

**NavMeshData**
Returns a newly built NavMeshData, or null if the NavMeshData was empty or an error occurred.
The newly built NavMeshData, or null if the NavMeshData was empty or an error occurred.

### Description

Builds a NavMesh data object from the provided input sources.

Note: that [NavMeshBuilder.BuildNavMeshData](AI.NavMeshBuilder.BuildNavMeshData.md) has same effect as creating a new empty [NavMeshData](AI.NavMeshData.md) and calling [NavMeshBuilder.UpdateNavMeshData](AI.NavMeshBuilder.UpdateNavMeshData.md).
