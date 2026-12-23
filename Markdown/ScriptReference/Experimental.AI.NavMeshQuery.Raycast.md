---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.AI.NavMeshQuery.Raycast.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.AI.NavMeshQuery.Raycast.html"
source_sha256: c8713ac061e6902b934d8ba53d83f44c60bdcb1a3452012575b2c7cfb46c294a
---

**Method group is Obsolete**

**Experimental**: this API is experimental and might be changed or removed in the future.

# [NavMeshQuery](Experimental.AI.NavMeshQuery.md).Raycast

## Declaration

```csharp
Obsolete 


public PathQueryStatus Raycast(out AI.NavMeshHit hit,
NavMeshLocation start,
Vector3 targetPosition,
int areaMask,
NativeArray<float> costs);
```

### Parameters

| Parameter | Description |
| --- | --- |
| hit | Holds the properties of the raycast resulting location. |
| start | The start location of the ray on the NavMesh. `start.polygon` must be of the type Experimental.AI.NavMeshPolyTypes.Ground. |
| targetPosition | The desired end of the ray, in world coordinates. |
| areaMask | Bitmask that correlates index positions with area types. The index goes from 0 to 31. In each relevant index position, you have to set the value to either 1 or 0. 1 indicates area types that the ray can pass through. 0 indicates area types that block the ray. This parameter is optional. If you leave out this parameter, it defaults to [NavMesh.AllAreas](AI.NavMesh.AllAreas.md). To learn more, see: [Areas and Costs](https://docs.unity3d.com/Packages/com.unity.ai.navigation@2.0/manual/AreasAndCosts.html). |
| costs | Array of custom cost values for all of the 32 possible area types. They act as multipliers to the distance reported by the ray when crossing various areas. This parameter is optional. If you omit it, it defaults to the area costs that you configured in the Project settings. To learn more, see [NavMesh.GetAreaCost](AI.NavMesh.GetAreaCost.md). |

### Returns

**PathQueryStatus**
`Success` if the ray can be correctly traced using the provided arguments.  
`Failure` if the `start` location is not valid in the query's NavMeshWorld, or if it is inside an area not permitted by the `areaMask` argument, or when it is on a [NavMeshLink](https://docs.unity3d.com/Packages/com.unity.ai.navigation@2.0/api/Unity.AI.Navigation.NavMeshLink.html)/AI.OffMeshLink.

### Description

Trace a line between two points on the NavMesh.

This method is similar to [NavMesh.Raycast](AI.NavMesh.Raycast.md), both of them sharing the same underlying implementation.  
The properties that make this one different are:

- it can be used in parallel [jobs](../Manual/JobSystem.md);
- it returns status flags indicating whether the operation succeeded or failed;
- the reported `hit.distance` is affected by the area costs;
- the resulting `hit.position` is not adjusted on the vertical axis according to the [HeightMesh](https://docs.unity3d.com/Packages/com.unity.ai.navigation@2.0/manual/HeightMesh.html), if that exists;
- it has the variant described below that returns also the list of polygons through which the ray passes.

The returned `hit.distance` represents the straight line between the start and termination point. It also takes into account the list of the provided area costs. It is the result of summing up all the distances covered by the ray over each separate area, multiplied by the cost of that respective area.  
  
First, the start location is verified to be valid in the NavMeshWorld, and the target point is mapped on the NavMesh. Then, a ray is traced from the start point towards the target. If the computation is successful, the `hit` data is filled with information about the furthest point that the ray has reached. This happens regardless of whether the path from the source to target has been obstructed.  
If the computation fails, the returned `hit` is filled with invalid data. Most notably, the `hit.distance` field gets the value `positiveInfinity`.  
  
If the raycast terminates on an outer edge, `hit.mask` is 0; otherwise it contains the area mask of the blocking polygon.  
  
You can use this function to check if an agent can walk unobstructed between two points on the NavMesh. For example, if your character has an evasive dodge move that needs space, you can shoot a ray from the character's location to multiple directions. This finds a spot where the character can dodge to.  
  
The Experimental.AI.NavMeshQuery.Raycast is different from the Physics raycast. The NavMeshQuery.Raycast can detect all kinds of navigation obstructions, for example holes in the ground. It can also climb up slopes, if the area is navigable.

```csharp
// TargetReachable
using Unity.Collections;
using UnityEngine;
using UnityEngine.AI;
using UnityEngine.Experimental.AI;

public class TargetReachable : MonoBehaviour
{
    public Transform target;
    NavMeshQuery m_NavQuery;
    NavMeshHit m_Hit;

    void OnEnable()
    {
        m_NavQuery = new NavMeshQuery(NavMeshWorld.GetDefaultWorld(), Allocator.Persistent);
    }

    void Update()
    {
        var startLocation = m_NavQuery.MapLocation(transform.position, Vector3.one, 0);
        var status = m_NavQuery.Raycast(out m_Hit, startLocation, target.position, NavMesh.AllAreas, new NativeArray<float>());
        if ((status & PathQueryStatus.Success) != 0)
        {
            Debug.DrawLine(transform.position, target.position, m_Hit.hit ? Color.red : Color.green);

            if (m_Hit.hit)
                Debug.DrawRay(m_Hit.position, Vector3.up, Color.red);
        }
    }

    void OnDisable()
    {
        m_NavQuery.Dispose();
    }
}
```

---

## Declaration

```csharp
Obsolete 


public PathQueryStatus Raycast(out AI.NavMeshHit hit,
NativeSlice<PolygonId> path,
out int pathCount,
NavMeshLocation start,
Vector3 targetPosition,
int areaMask,
NativeArray<float> costs);
```

### Parameters

| Parameter | Description |
| --- | --- |
| hit | Holds the properties of the raycast resulting location. |
| path | A buffer that will be filled with the sequence of polygons through which the ray passes. |
| pathCount | The reported number of polygons through which the ray has passed, all stored in the `path` buffer. It will not be greater than `path.Length`. |
| start | The start location of the ray on the NavMesh. `start.polygon` must be of the type Experimental.AI.NavMeshPolyTypes.Ground. |
| targetPosition | The desired end of the ray, in world coordinates. |
| areaMask | A bitfield that specifies which NavMesh areas can be traversed when the ray is traced. This parameter is optional. If you do not fill out this parameter, it defaults to [NavMesh.AllAreas](AI.NavMesh.AllAreas.md). |
| costs | Cost multipliers that affect the distance reported by the ray over different area types. This parameter is optional. If you omit it, it defaults to the area costs that you configured in the Project settings. |

### Returns

**PathQueryStatus**
`Success` if the ray can be correctly traced using the provided arguments.  
`Failure` if the `start` location is not valid in the query's NavMeshWorld, or if it is inside an area not permitted by the `areaMask` argument, or when it is on a [NavMeshLink](https://docs.unity3d.com/Packages/com.unity.ai.navigation@2.0/api/Unity.AI.Navigation.NavMeshLink.html)/AI.OffMeshLink.  
`BufferTooSmall` is part of the returned flags when the provided `path` buffer is not large enough to hold all the polygons that the ray passed through.

### Description

Trace a line between two points on the NavMesh, and return the list of polygons through which it passed.

Even if the `path` buffer is too small it will still hold as many polygons as it has room for, starting from the ray's origin location.  
  
Additional resources: Experimental.AI.PolygonId.

```csharp
// StraightPathFromRay
using Unity.Collections;
using UnityEngine;
using UnityEngine.AI;
using UnityEngine.Experimental.AI;

public class StraightPathFromRay : MonoBehaviour
{
    public Transform target;
    NavMeshQuery m_NavQuery;
    NavMeshHit m_Hit;
    NativeArray<PolygonId> m_Path;
    int m_PathCount;

    void OnEnable()
    {
        m_Path = new NativeArray<PolygonId>(3, Allocator.Persistent);
        m_NavQuery = new NavMeshQuery(NavMeshWorld.GetDefaultWorld(), Allocator.Persistent);
    }

    void Update()
    {
        var startLocation = m_NavQuery.MapLocation(transform.position, Vector3.one, 0);
        PathQueryStatus status = m_NavQuery.Raycast(out m_Hit, m_Path, out m_PathCount, startLocation, target.position, NavMesh.AllAreas, new NativeArray<float>());
        if ((status & PathQueryStatus.Success) != 0)
        {
            var bufferTooSmall = (status & PathQueryStatus.BufferTooSmall) != 0;
            Debug.DrawLine(transform.position, m_Hit.position, bufferTooSmall ? Color.black : Color.green);

            if (m_Hit.hit)
                Debug.DrawRay(m_Hit.position, Vector3.up, Color.red);
        }
    }

    void OnDisable()
    {
        m_NavQuery.Dispose();
        m_Path.Dispose();
    }
}
```
