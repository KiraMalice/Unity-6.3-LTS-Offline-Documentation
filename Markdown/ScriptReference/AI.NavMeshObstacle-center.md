---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshObstacle-center.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshObstacle-center.html"
source_sha256: 7b500bc7fe1bb70f828a0fc984bda938386f6e05eacb2a9d4046ecb00143175d
---

# [NavMeshObstacle](AI.NavMeshObstacle.md).center

## Declaration

```csharp
public Vector3 center;
```

### Description

The center of the obstacle, measured in the object's local space.

**Note:** When a [NavMeshObstacle](AI.NavMeshObstacle.md) is created the [center](AI.NavMeshObstacle-center.md) is set to zero.

```csharp
// Default center is (0, 0, 0)
using UnityEngine;
using UnityEngine.AI;

public class ExampleScript : MonoBehaviour
{
    void Start()
    {
        NavMeshObstacle navMeshObstacle = gameObject.AddComponent<NavMeshObstacle>();
        Debug.Log(navMeshObstacle.center);
    }
}
```
