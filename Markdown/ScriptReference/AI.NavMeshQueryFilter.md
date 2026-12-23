---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshQueryFilter.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshQueryFilter.html"
source_sha256: 2a0bda646e4ee3d6edfa3ae17a19d1c04fee4914a147ab157ceb12467ccbff7f
---

# NavMeshQueryFilter

struct in
UnityEngine.AI

/

Implemented in:[UnityEngine.AIModule](UnityEngine.AIModule.md)

## Declaration

```csharp

```

### Description

Specifies which agent type and areas to consider when searching the NavMesh.

This struct is used with the NavMesh query methods overloaded with the query filter argument.
Additional resources: [NavMesh.CalculatePath](AI.NavMesh.CalculatePath.md), [NavMesh.Raycast](AI.NavMesh.Raycast.md), [NavMesh.FindClosestEdge](AI.NavMesh.FindClosestEdge.md), [NavMesh.SamplePosition](AI.NavMesh.SamplePosition.md).

### Properties

| Property | Description |
| --- | --- |
| [agentTypeID](AI.NavMeshQueryFilter-agentTypeID.md) | The agent type ID, specifying which navigation meshes to consider for the query functions. |
| [areaMask](AI.NavMeshQueryFilter-areaMask.md) | A bitmask representing the traversable area types. |

### Public Methods

| Method | Description |
| --- | --- |
| [GetAreaCost](AI.NavMeshQueryFilter.GetAreaCost.md) | Returns the area cost multiplier for the given area type for this filter. |
| [SetAreaCost](AI.NavMeshQueryFilter.SetAreaCost.md) | Sets the pathfinding cost multiplier for this filter for a given area type. |
