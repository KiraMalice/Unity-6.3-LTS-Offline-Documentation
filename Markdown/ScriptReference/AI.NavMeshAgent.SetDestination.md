---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshAgent.SetDestination.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshAgent.SetDestination.html"
source_sha256: f4ee259eb478bcd377b75656decc543b252f980adbad1bb713eb8bffaf72179b
---

# [NavMeshAgent](AI.NavMeshAgent.md).SetDestination

## Declaration

```csharp
public bool SetDestination(Vector3 target);
```

### Parameters

| Parameter | Description |
| --- | --- |
| target | The target point to navigate to. |

### Returns

**bool**
True if the destination was requested successfully, otherwise false.

### Description

Sets or updates the destination thus triggering the calculation for a new path.

Note that the path may not become available until after a few frames later.
While the path is being computed, [pathPending](AI.NavMeshAgent-pathPending.md) will be true.
If a valid path becomes available then the agent will resume movement.

```csharp
using UnityEngine;
using UnityEngine.AI;

public class Example : MonoBehaviour
{
    NavMeshAgent myNavMeshAgent;
    void Start()
    {
        myNavMeshAgent = GetComponent<NavMeshAgent>();
    }

    void Update()
    {
        if (Input.GetMouseButtonDown(0))
        {
            SetDestinationToMousePosition();
        }
    }

    void SetDestinationToMousePosition()
    {
        RaycastHit hit;
        Ray ray = Camera.main.ScreenPointToRay(Input.mousePosition);
        if (Physics.Raycast(ray, out hit))
        {
            myNavMeshAgent.SetDestination(hit.point);
        }
    }
}
```
