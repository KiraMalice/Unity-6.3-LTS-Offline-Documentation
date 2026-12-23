---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.AI.NavMeshQuery.BeginFindPath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.AI.NavMeshQuery.BeginFindPath.html"
source_sha256: 385d6e86d41d0e85cc2a1d34509c5f29a797520bb616edebcc444981405df985
---

**Method group is Obsolete**

**Experimental**: this API is experimental and might be changed or removed in the future.

# [NavMeshQuery](Experimental.AI.NavMeshQuery.md).BeginFindPath

## Declaration

```csharp
Obsolete 


public PathQueryStatus BeginFindPath(NavMeshLocation start,
NavMeshLocation end,
int areaMask,
NativeArray<float> costs);
```

### Parameters

| Parameter | Description |
| --- | --- |
| costs | Array of custom cost values for all of the 32 possible area types. Each value must be at least `1.0f`. This parameter is optional and defaults to the area costs configured in the project settings. Additional resources: [NavMesh.GetAreaCost](AI.NavMesh.GetAreaCost.md). |
| areaMask | Bitmask with values of 1 set at the indices for areas that can be traversed, and values of 0 for areas that are not traversable. This parameter is optional and defaults to [NavMesh.AllAreas](AI.NavMesh.AllAreas.md), if omitted. Additional resources: [Areas and Costs](https://docs.unity3d.com/Packages/com.unity.ai.navigation@2.0/manual/AreasAndCosts.html). |
| start | The start location on the NavMesh for the path. |
| end | The location on the NavMesh where the path ends. |

### Returns

**PathQueryStatus**
`InProgress` if the operation was successful and the query is ready to search for a path.  
`Failure` if the query's NavMeshWorld or any of the received parameters are no longer valid.

### Description

Initiates a pathfinding operation between two locations on the NavMesh.

The path always begins at the specified location. If the desired end location is not directly accessible, the search algorithm tries to find a valid location nearby.  
Calling this method overrides the progress made by this Experimental.AI.NavMeshQuery in the previous pathfinding operation.  
  
Experimental.AI.NavMeshQuery.UpdateFindPath should be called after this method to process the path search.  
  
Additional resources: Experimental.AI.PathQueryStatus.
