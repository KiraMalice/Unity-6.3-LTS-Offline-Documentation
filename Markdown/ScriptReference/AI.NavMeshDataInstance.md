---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshDataInstance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshDataInstance.html"
source_sha256: ad31a812d3c4148b3d146dac54f2cab64a8003a6ff767132c32e9272947feadc
---

# NavMeshDataInstance

struct in
UnityEngine.AI

/

Implemented in:[UnityEngine.AIModule](UnityEngine.AIModule.md)

## Declaration

```csharp

```

### Description

The instance is returned when adding NavMesh data.

A valid NavMesh data instance is available to the navigation system. This means you can calculate paths etc. using that instance. You also need the instance if you want to remove the NavMesh data at a later time.  
  
Additional resources: [Remove](AI.NavMeshDataInstance.Remove.md), [NavMesh.AddNavMeshData](AI.NavMesh.AddNavMeshData.md), [NavMesh.RemoveNavMeshData](AI.NavMesh.RemoveNavMeshData.md).

### Properties

| Property | Description |
| --- | --- |
| [owner](AI.NavMeshDataInstance-owner.md) | Get or set the owning Object. |
| [valid](AI.NavMeshDataInstance-valid.md) | True if the NavMesh data is added to the navigation system - otherwise false (Read Only). |

### Public Methods

| Method | Description |
| --- | --- |
| [Remove](AI.NavMeshDataInstance.Remove.md) | Removes this instance from the NavMesh system. |
