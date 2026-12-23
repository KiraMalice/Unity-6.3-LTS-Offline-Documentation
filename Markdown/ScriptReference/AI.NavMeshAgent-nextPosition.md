---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshAgent-nextPosition.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshAgent-nextPosition.html"
source_sha256: c25780bd5071937f6738344772ffc33724d35972358af348a894dd52926c9de4
---

# [NavMeshAgent](AI.NavMeshAgent.md).nextPosition

## Declaration

```csharp
public Vector3 nextPosition;
```

### Description

Gets or sets the simulation position of the navmesh agent.

The position vector is in world space coordinates and units.  
  
The nextPosition is coupled to [Transform.position](Transform-position.md). In the default case the navmesh agent's Transform position will match the internal simulation position at the time the script Update function is called. This coupling can be turned on and off by setting [updatePosition](AI.NavMeshAgent-updatePosition.md).  
  
When [updatePosition](AI.NavMeshAgent-updatePosition.md) is true, the [Transform.position](Transform-position.md) reflects the simulated position, when false the position of the transform and the navmesh agent is not synchronized, and you'll see a difference between the two in general. When [updatePosition](AI.NavMeshAgent-updatePosition.md) is turned back on, the [Transform.position](Transform-position.md) will be immediately move to match nextPosition.  
  
By setting nextPosition you can directly control where the internal agent position should be. The agent will be moved towards the position, but is constrained by the navmesh connectivity and boundaries. As such it will be useful only if the positions are continuously updated and assessed.
Additional resources: [Warp](AI.NavMeshAgent.Warp.md) for teleporting a navmesh agent.

```csharp
using UnityEngine;
using UnityEngine.AI;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        // Update the transform position explicitly in the OnAnimatorMove callback
        GetComponent<NavMeshAgent>().updatePosition = false;
    }

    void OnAnimatorMove()
    {
        transform.position = GetComponent<NavMeshAgent>().nextPosition;
    }
}
```

Additionally it can be useful to control the agent position directly - especially if the
GO transform is controlled by something else - e.g. animator, physics, scripted or input.

```csharp
using UnityEngine;
using UnityEngine.AI;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public bool agentIsControlledByOther;
    void Update()
    {
        var agent = GetComponent<NavMeshAgent>();
        agent.updatePosition = !agentIsControlledByOther;
        if (agentIsControlledByOther)
        {
            GetComponent<NavMeshAgent>().nextPosition = transform.position;
        }
    }
}
```

Additional resources: [Move](AI.NavMeshAgent.Move.md) for moving the agent with a relative position.
