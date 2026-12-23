---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.AI.NavMeshLocation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.AI.NavMeshLocation.html"
source_sha256: e9f36a3659922fb30957e204694fe4857e6c7eac85e6763b13c62f435de2f79c
---

**Method group is Obsolete**

**Experimental**: this API is experimental and might be changed or removed in the future.

# NavMeshLocation

struct in
UnityEngine.Experimental.AI

/

Implemented in:[UnityEngine.AIModule](UnityEngine.AIModule.md)

## Declaration

```csharp
Obsolete
```

### Description

A world position that is guaranteed to be on the surface of the NavMesh.

The NavMeshLocation stores the position on the NavMesh surface together with the Experimental.AI.PolygonId of the NavMesh node containing that position. Using NavMeshLocations with Experimental.AI.NavMeshQuery operations remove the need to project the desired world position onto the NavMesh at the beginning of each and every operation.  
  
A NavMeshLocation can be invalid in two situations:
1. When it has been created empty, instead of being the result of a Experimental.AI.NavMeshQuery operation.
2. When the NavMesh has been removed or modified at the indicated position or in its close vicinity.  
  
If a NavMeshLocation is made invalid by a [NavMeshObstacle](AI.NavMeshObstacle.md) carving the NavMesh in its vicinity the NavMeshLocation returns to a valid state if the [NavMeshObstacle](AI.NavMeshObstacle.md) is removed. This is because removing a [NavMeshObstacle](AI.NavMeshObstacle.md) restores the NavMesh to its original form without regenerating it.  
  
Additional resources: Experimental.AI.NavMeshQuery.MapLocation, Experimental.AI.NavMeshQuery.IsValid, Experimental.AI.PolygonId.
