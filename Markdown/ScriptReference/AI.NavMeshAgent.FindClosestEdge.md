---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshAgent.FindClosestEdge.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshAgent.FindClosestEdge.html"
source_sha256: 4ade0615beb02c732d840ff8197da6813361998e8bde9bb11577d77062d2ebd1
---

# [NavMeshAgent](AI.NavMeshAgent.md).FindClosestEdge

## Declaration

```csharp
public bool FindClosestEdge(out AI.NavMeshHit hit);
```

### Parameters

| Parameter | Description |
| --- | --- |
| hit | Holds the properties of the resulting location. |

### Returns

**bool**
True if a nearest edge is found.

### Description

Locate the closest NavMesh edge.

The returned [NavMeshHit](AI.NavMeshHit.md) object contains the position
and details of the nearest point on the nearest edge of the
Navmesh. Since an edge typically corresponds to a wall or
other large object, this could be used to make a character
take cover as close to the wall as possible.

```csharp
using UnityEngine;
using UnityEngine.AI;
using System.Collections;

public class ExampleClass : MonoBehaviour {
    private NavMeshAgent agent;
    void Start() {
        agent = GetComponent<NavMeshAgent>();
    }

    void Update() {
        if (Input.GetMouseButtonDown(0))
            TakeCover();
    }

    void TakeCover() {
        NavMeshHit hit;
        if (agent.FindClosestEdge(out hit))
            agent.SetDestination(hit.position);
    }
}
```
