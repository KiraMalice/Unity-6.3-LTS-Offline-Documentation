---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.AI.NavMeshQuery.GetPathResult.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.AI.NavMeshQuery.GetPathResult.html"
source_sha256: 60ad8a1b724b8e2db7de751fcde2fbbbecce70efeb4210f144ef7f7e15b981e8
---

**Method group is Obsolete**

**Experimental**: this API is experimental and might be changed or removed in the future.

# [NavMeshQuery](Experimental.AI.NavMeshQuery.md).GetPathResult

## Declaration

```csharp
Obsolete 


public int GetPathResult(NativeSlice<PolygonId> path);
```

### Parameters

| Parameter | Description |
| --- | --- |
| path | Data array to be filled with the sequence of NavMesh nodes that comprises the found path. |

### Returns

**int**
Number of path nodes successfully copied into the provided array.

### Description

Copies into the provided array the list of NavMesh nodes that form the path found by the NavMeshQuery operation.

Must be called at the end of a successful Experimental.AI.NavMeshQuery.BeginFindPath - Experimental.AI.NavMeshQuery.UpdateFindPath - Experimental.AI.NavMeshQuery.EndFindPath sequence in order to obtain the resulting path.  
  
Can be called multiple times as long as Experimental.AI.NavMeshQuery.BeginFindPath has not been called for that same query.  
  
If the resulting path, stored in the query, is longer than the length of the provided array, the nodes are still copied (from the beginning of the path up to the array's length).  
  
**Important:** If the start NavMesh node of the path has been removed by a NavMesh modification since the initial `BeginFindPath` call of the pathfinding operation, the returned path will be empty.
