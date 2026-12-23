---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.AI.NavMeshWorld.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.AI.NavMeshWorld.html"
source_sha256: 0650b6efbdb03a1e81c72ce71d3750cfc9eff0bc3287f0ccde1c2a17c98199bf
---

**Method group is Obsolete**

**Experimental**: this API is experimental and might be changed or removed in the future.

# NavMeshWorld

struct in
UnityEngine.Experimental.AI

/

Implemented in:[UnityEngine.AIModule](UnityEngine.AIModule.md)

## Declaration

```csharp
Obsolete
```

### Description

Assembles together a collection of NavMesh surfaces and links that are used as a whole for performing navigation operations.

Operations are initialized against one world, can use only the NavMeshes inside that world and are not aware of the existence of any other NavMeshWorld.  
  
Copying this object only produces a new reference to the same NavMesh data, it does not duplicate the data in memory.  
  
**Important note:** Currently only a single NavMesh world can be used and a reference to it can be obtained through the Experimental.AI.NavMeshWorld.GetDefaultWorld method. In the future, multiple NavMesh worlds will be able to be created and any two of them will be completely isolated from each other.  
  
Additional resources: Experimental.AI.NavMeshQuery.
