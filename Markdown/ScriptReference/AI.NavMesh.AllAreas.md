---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMesh.AllAreas.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMesh.AllAreas.html"
source_sha256: f090aa85f68a55b7e45d58ff09f94cc65e22a42b6150aef3a9668524601abed6
---

# [NavMesh](AI.NavMesh.md).AllAreas

## Declaration

```csharp
public static int AllAreas;
```

### Description

Area mask constant that includes all NavMesh areas.

Use the mask in query functions, such as [Raycast](AI.NavMesh.Raycast.md), to indicate that all NavMesh area types are accepted.

```csharp
// TargetReachable
using UnityEngine;
using UnityEngine.AI;

public class TargetReachable : MonoBehaviour
{
    public Transform target;
    private NavMeshHit hit;
    private bool blocked = false;

    void Update()
    {
        // Allow pass through all area types when testing if the target position
        // is reachable from the transform location.
        blocked = NavMesh.Raycast(transform.position, target.position, out hit, NavMesh.AllAreas);
        Debug.DrawLine(transform.position, target.position, blocked ? Color.red : Color.green);
        if (blocked)
            Debug.DrawRay(hit.position, Vector3.up, Color.red);
    }
}
```

Additional resources:
[Areas and Costs](https://docs.unity3d.com/Packages/com.unity.ai.navigation@2.0/manual/AreasAndCosts.html) to learn how to use different Area types.
