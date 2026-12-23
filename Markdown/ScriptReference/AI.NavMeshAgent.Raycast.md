---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshAgent.Raycast.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshAgent.Raycast.html"
source_sha256: 7efdee78661a226304f075e08fce0e36b0254ab587916429ffccee8f964cf280
---

# [NavMeshAgent](AI.NavMeshAgent.md).Raycast

## Declaration

```csharp
public bool Raycast(Vector3 targetPosition,
out AI.NavMeshHit hit);
```

### Parameters

| Parameter | Description |
| --- | --- |
| targetPosition | The desired end position of movement. |
| hit | Properties of the obstacle detected by the ray (if any). |

### Returns

**bool**
True if there is an obstacle between the agent and the target position, otherwise false.

### Description

Trace a straight path towards a target postion in the NavMesh without moving the agent.

This function follows the path of a "ray" between the agent's
position and the specified target position. If an obstruction is
encountered along the line then a true value is returned and
the position and other details of the obstructing object are stored
in the `hit` parameter. This can be used to check if there is a clear
shot or line of sight between a character and a target object.
This function is preferable to the similar [Physics.Raycast](Physics.Raycast.md)
because the line tracing is performed in a simpler way using the navmesh
and has a lower processing overhead.

```csharp
using UnityEngine;
using UnityEngine.AI;

public class ExampleClass : MonoBehaviour
{
    public Transform target;
    private NavMeshAgent agent;

    void Start()
    {
        agent = GetComponent<NavMeshAgent>();
    }

    void Update()
    {
        NavMeshHit hit;
        if (!agent.Raycast(target.position, out hit))
        {
            // Target is "visible" from our position.
        }
    }
}
```
