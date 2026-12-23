---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshPath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshPath.html"
source_sha256: 9cb864703b9e62a33775d9e9f8240d7c762c28a3b65089dac2f601ae4ebf70a8
---

# NavMeshPath

class in
UnityEngine.AI

/

Implemented in:[UnityEngine.AIModule](UnityEngine.AIModule.md)

## Declaration

```csharp

```

### Description

A path as calculated by the navigation system.

The path is represented as a list of waypoints stored in the [corners](AI.NavMeshPath-corners.md) array. These points are not set directly from user scripts but a NavMeshPath with points correctly assigned is returned by the [NavMesh.CalculatePath](AI.NavMesh.CalculatePath.md) function and the [NavMeshAgent.path](AI.NavMeshAgent-path.md) property.

### Properties

| Property | Description |
| --- | --- |
| [corners](AI.NavMeshPath-corners.md) | Corner points of the path. (Read Only) |
| [status](AI.NavMeshPath-status.md) | Status of the path. (Read Only) |

### Constructors

| Constructor | Description |
| --- | --- |
| [NavMeshPath](AI.NavMeshPath-ctor.md) | NavMeshPath constructor. |

### Public Methods

| Method | Description |
| --- | --- |
| [ClearCorners](AI.NavMeshPath.ClearCorners.md) | Erase all corner points from path. |
| [GetCornersNonAlloc](AI.NavMeshPath.GetCornersNonAlloc.md) | Calculate the corners for the path. |
