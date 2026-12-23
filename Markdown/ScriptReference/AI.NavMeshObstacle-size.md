---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshObstacle-size.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshObstacle-size.html"
source_sha256: 0da1a4d3747841807ef2e63a92827879cfb22ea4dcb9499e899aadaaa63d3b5b
---

# [NavMeshObstacle](AI.NavMeshObstacle.md).size

## Declaration

```csharp
public Vector3 size;
```

### Description

The size of the obstacle, measured in the object's local space.

The size will be scaled by the transform's scale.

```csharp
using UnityEngine;
using UnityEngine.AI;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        NavMeshObstacle obstacle = GetComponent<NavMeshObstacle>();
        Mesh mesh = GetComponent<MeshFilter>().mesh;
        obstacle.shape = NavMeshObstacleShape.Box;
        obstacle.size = mesh.bounds.size;
    }
}
```
