---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.AI.NavMeshQuery.MoveLocation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.AI.NavMeshQuery.MoveLocation.html"
source_sha256: c2750afd09910ce364c305835c3aa4fda1c9577109ba6433c4c6d648db1299a2
---

**Method group is Obsolete**

**Experimental**: this API is experimental and might be changed or removed in the future.

# [NavMeshQuery](Experimental.AI.NavMeshQuery.md).MoveLocation

## Declaration

```csharp
Obsolete 


public NavMeshLocation MoveLocation(NavMeshLocation location,
Vector3 target,
int areaMask);
```

### Parameters

| Parameter | Description |
| --- | --- |
| location | Position to be moved across the NavMesh surface. |
| target | World position you require the agent to move to. |
| areaMask | Bitmask with values of 1 set at the indices corresponding to areas that can be traversed, and with values of 0 for areas that should not be traversed. This parameter can be omitted, in which case it defaults to [NavMesh.AllAreas](AI.NavMesh.AllAreas.md). Additional resources: [Areas and Costs](https://docs.unity3d.com/Packages/com.unity.ai.navigation@2.0/manual/AreasAndCosts.html). |

### Returns

**NavMeshLocation**
A new location on the NavMesh placed as closely as possible to the specified `target` position.  
The start `location` is returned when that start is inside an area which is not allowed by the `areaMask`.

### Description

Translates a NavMesh location to another position without losing contact with the surface.

Returns the location on the NavMesh that is closest to the `target` position and that also has a continuous connection on the NavMesh surface through the allowed area types all the way to the start position specified by the `location` parameter. If the `target` position is outside the edges of the surface or of its allowed areas, a position at the edge is returned.  
  
The movement does not cross [NavMeshLinks](https://docs.unity3d.com/Packages/com.unity.ai.navigation@2.0/api/Unity.AI.Navigation.NavMeshLink.html) or [OffMeshLinks](AI.OffMeshLink.md).  
  
The result might not be accurate (the closest) if the `pathNodePoolSize` value in the NavMeshQuery initialization was not large enough to accommodate all the nodes that needed to be traversed in order to find a connection between `location.position` and `target`.  
  
Additional resources: Experimental.AI.NavMeshQuery.MoveLocations, Experimental.AI.NavMeshQuery.MoveLocationsInSameAreas.
