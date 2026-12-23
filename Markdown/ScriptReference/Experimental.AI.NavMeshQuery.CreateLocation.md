---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.AI.NavMeshQuery.CreateLocation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.AI.NavMeshQuery.CreateLocation.html"
source_sha256: 73ba0ab087ba2dd5c9ef10350eaa8367c23f2292d219a26530c4a1cc3fca91e1
---

**Method group is Obsolete**

**Experimental**: this API is experimental and might be changed or removed in the future.

# [NavMeshQuery](Experimental.AI.NavMeshQuery.md).CreateLocation

## Declaration

```csharp
Obsolete 


public NavMeshLocation CreateLocation(Vector3 position,
PolygonId polygon);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | World position of the Experimental.AI.NavMeshLocation to be created. |
| polygon | Valid identifier for the NavMesh node. |

### Returns

**NavMeshLocation**
Object containing the desired position and NavMesh node.

### Description

Returns a valid Experimental.AI.NavMeshLocation for a position and a polygon provided by the user.

The returned position will be the point on the surface of the required NavMesh polygon that is closest to the specified position.  
  
Other methods for obtaining reliable positions on the NavMesh are: Experimental.AI.NavMeshQuery.MapLocation, Experimental.AI.NavMeshQuery.MoveLocation and Experimental.AI.NavMeshQuery.GetPortalPoints.
