---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshHit.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshHit.html"
source_sha256: a852e2251e48ab7452be93678f74f8776835fa636fe6f80d2c275249692fcff9
---

# NavMeshHit

struct in
UnityEngine.AI

/

Implemented in:[UnityEngine.AIModule](UnityEngine.AIModule.md)

## Declaration

```csharp

```

### Description

Information about a position that is the result of a query ran on the NavMesh.

The object represents a valid result if the `distance` and `position` properties have finite values. Otherwise, the object represents a result that could not be calculated from the input data provided to the query. Refer to the documentation of each query method for details about the situations that produce invalid results.  
  
**Note:** You can use `float.isFinite()` to determine whether a value is finite.

```csharp
using UnityEngine;
using UnityEngine.AI;

public class ShowLineOfSightToTarget : MonoBehaviour
{
    public Transform target;
    NavMeshHit m_RayEnd;

    void Update()
    {
        // Detect whether a NavMesh edge blocks a straight path to the target.
        NavMesh.Raycast(transform.position, target.position, out m_RayEnd, NavMesh.AllAreas);
        var isRaySegmentOnNavMesh = float.IsFinite(m_RayEnd.distance);
        if (isRaySegmentOnNavMesh)
        {
            Debug.DrawLine(transform.position, m_RayEnd.position, m_RayEnd.hit ? Color.red : Color.green);
            Debug.DrawLine(m_RayEnd.position, target.position, Color.gray);
            if (m_RayEnd.hit)
            {
                Debug.DrawLine(m_RayEnd.position, m_RayEnd.position + Vector3.up, Color.red);
                Debug.DrawLine(m_RayEnd.position, m_RayEnd.position + m_RayEnd.normal, Color.yellow);
            }
        }
        else
        {
            Debug.DrawLine(transform.position, target.position, Color.magenta);
        }
    }
}
```

Additional resources: [NavMesh.SamplePosition](AI.NavMesh.SamplePosition.md), [NavMesh.FindClosestEdge](AI.NavMesh.FindClosestEdge.md), [NavMesh.Raycast](AI.NavMesh.Raycast.md), [NavMeshAgent.FindClosestEdge](AI.NavMeshAgent.FindClosestEdge.md), [NavMeshAgent.Raycast](AI.NavMeshAgent.Raycast.md), [NavMeshAgent.SamplePathPosition](AI.NavMeshAgent.SamplePathPosition.md).

### Properties

| Property | Description |
| --- | --- |
| [distance](AI.NavMeshHit-distance.md) | Distance to the point of hit. |
| [hit](AI.NavMeshHit-hit.md) | Flag set when the query encounters a particular valid situation. |
| [mask](AI.NavMeshHit-mask.md) | Bitmask that specifies the NavMesh area type at the point of hit. |
| [normal](AI.NavMeshHit-normal.md) | Normal of the polygon edge where the query terminates. |
| [position](AI.NavMeshHit-position.md) | Position of hit. |
