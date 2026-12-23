---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMesh.AddNavMeshData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMesh.AddNavMeshData.html"
source_sha256: c1e55b8d13ee9ed00703056dd58a3b7d6ac34829c674fd14a0910b953be8ac8d
---

# [NavMesh](AI.NavMesh.md).AddNavMeshData

## Declaration

```csharp
public static AI.NavMeshDataInstance AddNavMeshData(AI.NavMeshData navMeshData);
```

### Parameters

| Parameter | Description |
| --- | --- |
| navMeshData | Contains the data for the navmesh. |

### Returns

**NavMeshDataInstance**
Representing the added navmesh.

### Description

Adds the specified NavMeshData to the game.

This makes the NavMesh data available for agents and NavMesh queries. Returns an instance for later removing the NavMesh data from the runtime.  
  
The instance returned will be valid unless the NavMesh data could not be added - e.g. due to running out of memory or navmesh data being loaded from a corrupted file.  
  
Additional resources: [NavMeshDataInstance](AI.NavMeshDataInstance.md), [RemoveNavMeshData](AI.NavMesh.RemoveNavMeshData.md).

---

## Declaration

```csharp
public static AI.NavMeshDataInstance AddNavMeshData(AI.NavMeshData navMeshData,
Vector3 position,
Quaternion rotation);
```

### Parameters

| Parameter | Description |
| --- | --- |
| navMeshData | Contains the data for the navmesh. |
| position | Translate the navmesh to this position. |
| rotation | Rotate the navmesh to this orientation. |

### Returns

**NavMeshDataInstance**
Representing the added navmesh.

### Description

Adds the specified NavMeshData to the game.

This function is similar to [AddNavMeshData](AI.NavMesh.AddNavMeshData.md) above, but the position and rotation specified is applied in addition to the position and rotation where the NavMesh data was baked.

```csharp
using UnityEngine;
using UnityEngine.AI;

class Example : MonoBehaviour
{
    public NavMeshData data;
    NavMeshDataInstance[] instances = new NavMeshDataInstance[2];

    public void OnEnable()
    {
        // Add an instance of navmesh data
        instances[0] = NavMesh.AddNavMeshData(data);

        // Add another instance of the same navmesh data - displaced and rotated
        instances[1] = NavMesh.AddNavMeshData(data, new Vector3(0, 5, 0), Quaternion.AngleAxis(90, Vector3.up));
    }

    public void OnDisable()
    {
        instances[0].Remove();
        instances[1].Remove();
    }
}
```
