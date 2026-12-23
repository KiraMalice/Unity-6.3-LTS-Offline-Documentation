---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.AI.NavMeshQuery.MapLocation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.AI.NavMeshQuery.MapLocation.html"
source_sha256: f12d0cce88a82f2a04c8fa56823357875c208d67f4cf373f6ea9f9e5da98b3fa
---

**Method group is Obsolete**

**Experimental**: this API is experimental and might be changed or removed in the future.

# [NavMeshQuery](Experimental.AI.NavMeshQuery.md).MapLocation

## Declaration

```csharp
Obsolete 


public NavMeshLocation MapLocation(Vector3 position,
Vector3 extents,
int agentTypeID,
int areaMask);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | World position for which the closest point on the NavMesh needs to be found. |
| extents | Maximum distance, from the specified `position`, expanding along all three axes, within which NavMesh surfaces are searched. |
| agentTypeID | Identifier for the agent type whose NavMesh surfaces should be selected for this operation. The *Humanoid* agent type exists for all NavMeshes and has an ID of 0. Other agent types can be defined manually through the Editor. A separate NavMesh surface needs to be baked for each agent type. |
| areaMask | Bitmask used to represent areas of the NavMesh that should (value of 1) or shouldn't (values of 0) be sampled. This parameter is optional and defaults to [NavMesh.AllAreas](AI.NavMesh.AllAreas.md) if unspecified. Additional resources: [Areas and Costs](https://docs.unity3d.com/Packages/com.unity.ai.navigation@2.0/manual/AreasAndCosts.html). |

### Returns

**NavMeshLocation**
An object with position and valid Experimental.AI.PolygonId - when a point on the NavMesh has been found.  
An invalid object - when no NavMesh surface with the desired features has been found within the search area. Additional resources: Experimental.AI.NavMeshQuery.IsValid.

### Description

Finds the closest point and Experimental.AI.PolygonId on the NavMesh for a given world position.

The search only applies to the specified type of NavMesh surface, for one or more desired area types and is limited to within the specified search area. It does not search for positions on [NavMeshLinks](https://docs.unity3d.com/Packages/com.unity.ai.navigation@2.0/api/Unity.AI.Navigation.NavMeshLink.html) or [OffMeshLinks](AI.OffMeshLink.md).  
  
Nearby NavMesh surfaces directly above or below the specified position are preferred. When there are none up or down within the specified search extents the surfaces closest sideways are sampled.  
  
Additional resources: [NavMesh.SamplePosition](AI.NavMesh.SamplePosition.md).
