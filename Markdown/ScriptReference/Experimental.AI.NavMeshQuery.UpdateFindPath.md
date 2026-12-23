---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.AI.NavMeshQuery.UpdateFindPath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.AI.NavMeshQuery.UpdateFindPath.html"
source_sha256: 2829a525b0321f9f4db6cf66fead61e2abb9c89c38fd84ff08a39c2f04345afe
---

**Method group is Obsolete**

**Experimental**: this API is experimental and might be changed or removed in the future.

# [NavMeshQuery](Experimental.AI.NavMeshQuery.md).UpdateFindPath

## Declaration

```csharp
Obsolete 


public PathQueryStatus UpdateFindPath(int iterations,
out int iterationsPerformed);
```

### Parameters

| Parameter | Description |
| --- | --- |
| iterations | Maximum number of nodes to be traversed by the search algorithm during this call. |
| iterationsPerformed | Outputs the actual number of nodes that have been traversed during this call. |

### Returns

**PathQueryStatus**
`InProgress` if the search needs to continue further by calling `UpdateFindPath` again.  
`Success` if the search is completed and a path has been found or not.  
`Failure` if the search for the desired position could not be completed because the NavMesh has changed significantly since the search was initiated.  
Additionally the returned value can contain the `OutOfNodes` flag when the `pathNodePoolSize` parameter for the NavMeshQuery initialization was not large enough to accommodate the search space.

### Description

Continues a path search that is in progress.

The operation needs to have been initialized previously with Experimental.AI.NavMeshQuery.BeginFindPath and it will run until the entire route is found or the specified number of iterations have been executed.  
  
As long as the previous call returned a state of `InProgress` this method can be called repeatedly, across different frames, until the operation is successful. Use Experimental.AI.NavMeshQuery.EndFindPath afterwards to prepare the path data for retrieval, along with the number of contained nodes.  
  
Additional resources: Experimental.AI.PathQueryStatus.
