---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMesh.RemoveNavMeshData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMesh.RemoveNavMeshData.html"
source_sha256: bdeaf7dc09dfbe1b7aa89be6333bfd08bc17ecff9ef16a5a6c610c455fa26a58
---

# [NavMesh](AI.NavMesh.md).RemoveNavMeshData

## Declaration

```csharp
public static void RemoveNavMeshData(AI.NavMeshDataInstance handle);
```

### Parameters

| Parameter | Description |
| --- | --- |
| handle | The instance of a NavMesh to remove. |

### Description

Removes the specified [NavMeshDataInstance](AI.NavMeshDataInstance.md) from the game, making it unavailable for agents and queries.

Use the instance returned by [AddNavMeshData](AI.NavMesh.AddNavMeshData.md) to remove the corresponding NavMesh data. If the instance is not valid, e.g. has been removed before, the call has no effect.  
  
Additional resources: [NavMeshDataInstance.Remove](AI.NavMeshDataInstance.Remove.md), [RemoveAllNavMeshData](AI.NavMesh.RemoveAllNavMeshData.md).
