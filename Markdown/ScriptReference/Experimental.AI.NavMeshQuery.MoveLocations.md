---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.AI.NavMeshQuery.MoveLocations.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.AI.NavMeshQuery.MoveLocations.html"
source_sha256: e65693f947e033f06adfa75c1087792033a195fad7d45f81008a990d397506f3
---

**Method group is Obsolete**

**Experimental**: this API is experimental and might be changed or removed in the future.

# [NavMeshQuery](Experimental.AI.NavMeshQuery.md).MoveLocations

## Declaration

```csharp
Obsolete 


public void MoveLocations(NativeSlice<NavMeshLocation> locations,
NativeSlice<Vector3> targets,
NativeSlice<int> areaMasks);
```

### Parameters

| Parameter | Description |
| --- | --- |
| locations | Array of positions to be moved across the NavMesh surface. At the end of the method call this array contains the resulting locations. |
| targets | World positions to be used as movement targets by the agent. |
| areaMasks | Filters for the areas which can be traversed during the movement to each of the locations. |

### Description

Translates a series of NavMesh locations to other positions without losing contact with the surface.

Does the exact same thing as Experimental.AI.NavMeshQuery.MoveLocation only it acts sequentially on a batch of locations, given their respective targets and area filters. All three array parameters must have the same length.  
  
The results are returned in-place in the `locations` array.  
  
Additional resources: Experimental.AI.NavMeshQuery.MoveLocationsInSameAreas, Experimental.AI.NavMeshLocation.
