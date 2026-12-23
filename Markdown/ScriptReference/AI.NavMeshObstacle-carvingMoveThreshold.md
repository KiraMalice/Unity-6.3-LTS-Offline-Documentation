---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMeshObstacle-carvingMoveThreshold.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMeshObstacle-carvingMoveThreshold.html"
source_sha256: 9caf5cc4cdc764ccc04c701ac9b30c5dbdb37217a4cb42055b6a77346966ec00
---

# [NavMeshObstacle](AI.NavMeshObstacle.md).carvingMoveThreshold

## Declaration

```csharp
public float carvingMoveThreshold;
```

### Description

Threshold distance for updating a moving carved hole (when carving is enabled).

If the [NavMeshObstacle](AI.NavMeshObstacle.md) has moved a distance shorter than the threshold since last carving then the navmesh will not be updated.  
  
Additional resources: [carving](AI.NavMeshObstacle-carving.md).
