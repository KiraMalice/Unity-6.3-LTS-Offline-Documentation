---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.AI.NavMeshQuery.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.AI.NavMeshQuery.html"
source_sha256: d81e02068801e27650229095085755c39e7c08848242b5a37500d343c137b2cc
---

**Method group is Obsolete**

**Experimental**: this API is experimental and might be changed or removed in the future.

# NavMeshQuery

struct in
UnityEngine.Experimental.AI

/

Implemented in:[UnityEngine.AIModule](UnityEngine.AIModule.md)

## Declaration

```csharp
Obsolete
```

### Description

Object used for doing navigation operations in a Experimental.AI.NavMeshWorld.

NavMeshQuery operations can be executed inside jobs ([IJob](Unity.Jobs.IJob.md), [IJobParallelFor](Unity.Jobs.IJobParallelFor.md)), as opposed to the operations in the [NavMesh](AI.NavMesh.md)-related structures.  
  
To obtain a path between two locations on the NavMesh, you must create a NavMeshQuery with a `pathNodePoolSize` value in the range from 1 to 65,535. After creating a NavMeshQuery, you must call the following methods in this order: `BeginFindPath`, `UpdateFindPath` (can be repeated), `EndFindPath`, `GetPathResult`. These methods store state data within the NavMeshQuery. Other methods can be called in any order since they do not change state data.  
  
All methods throw exceptions if any of their parameters are not valid when executed in the Editor.  
  
**Note:** The intended feature set for NavMeshQuery is not yet fully complete.
