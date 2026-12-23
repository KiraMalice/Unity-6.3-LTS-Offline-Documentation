---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.AI.PolygonId.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.AI.PolygonId.html"
source_sha256: fbd22f8f628d014e88ac57fce8f74ef8f0c9a0d8ba7bc8d5cc2edf979e4d6676
---

**Method group is Obsolete**

**Experimental**: this API is experimental and might be changed or removed in the future.

# PolygonId

struct in
UnityEngine.Experimental.AI

/

Implemented in:[UnityEngine.AIModule](UnityEngine.AIModule.md)

## Declaration

```csharp
Obsolete
```

### Description

Represents a compact identifier for the data of a NavMesh node.

It is used in Experimental.AI.NavMeshQuery operations for pinpointing and getting access to relevant nodes in the NavMesh. Each node can be used by only one type of agent. Additional resources: [NavMeshSurface](https://docs.unity3d.com/Packages/com.unity.ai.navigation@2.0/api/Unity.AI.Navigation.NavMeshSurface.html).  
  
This identifier becomes invalid once the node gets removed from the NavMesh, either by completely removing the surface or by modifying the surface in the node's immediate vicinity.  
  
Additional resources: Experimental.AI.NavMeshQuery.IsValid.
