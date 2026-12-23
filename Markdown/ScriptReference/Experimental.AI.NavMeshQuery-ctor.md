---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.AI.NavMeshQuery-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.AI.NavMeshQuery-ctor.html"
source_sha256: fa3f2d4b1dda469547666864d0a94746500e5c5e325908f7a4c01ba9b0a746dc
---

**Method group is Obsolete**

**Experimental**: this API is experimental and might be changed or removed in the future.

# NavMeshQuery Constructor

## Declaration

```csharp
Obsolete 


public NavMeshQuery(NavMeshWorld world,
Unity.Collections.Allocator allocator,
int pathNodePoolSize);
```

### Parameters

| Parameter | Description |
| --- | --- |
| world | NavMeshWorld object used as an entry point to the collection of NavMesh objects. This object that can be used by query operations. |
| allocator | Label indicating the desired life time of the object. (**Known issue:** Currently `allocator` has no effect). |
| pathNodePoolSize | The number of nodes temporarily stored in the query during search operations. The maximum number of nodes is 65,535. By default, if unspecified, the number of nodes is set to 0. |

### Description

Creates the Experimental.AI.NavMeshQuery object and allocates memory to store NavMesh node information, if required.

You must specify a pathNodePoolSize greater than 0 to use the NavMeshQuery object for pathfinding methods (`BeginFindPath`, `UpdateFindPath`, `EndFindPath`, `GetPathResult` ). If the node pool size for the NavMeshQuery object is too small, the pathfinding method returns a Experimental.AI.PathQueryStatus.OutOfNodes status. The range of pathNodePoolSize is 0 through 65,535.
