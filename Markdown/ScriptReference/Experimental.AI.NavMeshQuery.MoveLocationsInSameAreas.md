---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.AI.NavMeshQuery.MoveLocationsInSameAreas.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.AI.NavMeshQuery.MoveLocationsInSameAreas.html"
source_sha256: b10f2e52e3026d45e356ec5acd2a2420d33e679848ef19440df0236956a1693b
---

**Method group is Obsolete**

**Experimental**: this API is experimental and might be changed or removed in the future.

# [NavMeshQuery](Experimental.AI.NavMeshQuery.md).MoveLocationsInSameAreas

## Declaration

```csharp
Obsolete 


public void MoveLocationsInSameAreas(NativeSlice<NavMeshLocation> locations,
NativeSlice<Vector3> targets,
int areaMask);
```

### Parameters

| Parameter | Description |
| --- | --- |
| locations | Array of positions to be moved across the NavMesh surface. At the end of the method call this array contains the resulting locations. |
| targets | World positions you want the agent to reach when moving to each of the locations. |
| areaMask | Filters for the areas which can be traversed during the movement to each of the locations. |

### Description

Translates a series of NavMesh locations to other positions without losing contact with the surface, given one common area filter for all of them.

Does the exact same thing as Experimental.AI.NavMeshQuery.MoveLocations only it applies the same area filter to all the movements.  
  
Additional resources: Experimental.AI.NavMeshQuery.MoveLocation, Experimental.AI.NavMeshLocation.
