---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.AI.NavMeshQuery.EndFindPath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.AI.NavMeshQuery.EndFindPath.html"
source_sha256: 149f21e4202d01ecba02c305a2f6342c545d4ac6fd8a4c684e9f045abe664fa4
---

**Method group is Obsolete**

**Experimental**: this API is experimental and might be changed or removed in the future.

# [NavMeshQuery](Experimental.AI.NavMeshQuery.md).EndFindPath

## Declaration

```csharp
Obsolete 


public PathQueryStatus EndFindPath(out int pathSize);
```

### Parameters

| Parameter | Description |
| --- | --- |
| pathSize | A reference to an int which will be set to the number of NavMesh nodes in the found path. |

### Returns

**PathQueryStatus**
`Success` when the number of nodes in the path was retrieved correctly.  
`PartialPath` when a path was found but it falls short of the desired end location.  
`Failure` when the path size can not be evaluated because the preceding call to `UpdateFindPath` was not successful.

### Description

Obtains the number of nodes in the path that has been computed during a successful Experimental.AI.NavMeshQuery.UpdateFindPath operation.

This method prepares the path data so that Experimental.AI.NavMeshQuery.GetPathResult can be used afterward to retrieve the actual array of Experimental.AI.PolygonId values that make up the path.  
  
**Important:** This method should only be called once at the end of the pathfinding operation. Calling it multiple times may ruin the stored path.  
  
Additional resources: Experimental.AI.PathQueryStatus.
