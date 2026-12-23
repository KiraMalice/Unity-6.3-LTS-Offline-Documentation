---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshHit-position.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshHit-position.html"
source_sha256: 43aa53d4925d909565b180c3964c6baa4940564b19f49613b1e3033e240f8756
---

# [NavMeshHit](AI.NavMeshHit.md).position

## Declaration

```csharp
public Vector3 position;
```

### Description

Position of hit.

It is a position that a **NavMesh Agent** can move to, if it has a [agentTypeID](AI.NavMeshAgent-agentTypeID.md) value that matches the [agentTypeID](AI.NavMeshBuildSettings-agentTypeID.md) of the NavMesh at that position. The position lies inside a NavMesh polygon. When the NavMesh also contains [HeightMesh](AI.NavMeshBuildSettings-buildHeightMesh.md) data, the position aligns to the HeightMesh polygon that is closest on the vertical axis.  
  
If the position coordinates are not finite, the entire NavMeshHit object represents the result of an invalid query.  
  
Additional resources: [NavMeshAgent.SetDestination](AI.NavMeshAgent.SetDestination.md), [NavMeshAgent.Warp](AI.NavMeshAgent.Warp.md), [NavMeshAgent.Move](AI.NavMeshAgent.Move.md).
